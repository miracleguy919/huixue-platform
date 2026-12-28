"""Verify trusted, locally archived releases in isolated, disposable directories."""
import hashlib
import json
import subprocess
import sys
import tempfile
import time
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import build_opener, ProxyHandler


def require(value, message):
    if not value:
        raise RuntimeError(message)


def install(root, label, dest):
    pkg = root / ("huixue-" + label + ".zip")
    manifest = json.loads(pkg.with_suffix(".json").read_text(encoding="ascii"))
    digest = hashlib.sha256(pkg.read_bytes()).hexdigest()
    require(manifest["tag"] == label and manifest["file"] == pkg.name, "wrong manifest")
    require(digest == manifest["sha256"] == pkg.with_suffix(".sha256").read_text().split()[0],
            "checksum mismatch")
    with zipfile.ZipFile(pkg) as archive:
        require(archive.comment.decode() == manifest["commit"], "wrong source")
        archive.extractall(dest)
    path = dest / "huixue"
    require("v" + (path / "VERSION").read_text().strip() == label, "wrong version")
    return path, manifest


def start(path, port=0):
    proc = subprocess.Popen([sys.executable, "-u", "app.py", "--port", str(port)],
                            cwd=path, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    line = proc.stdout.readline()
    if not line.startswith("HEALTHY "):
        stop(proc)
        raise RuntimeError("service start failed")
    return proc, line.split()[1]


def stop(proc):
    if proc.poll() is None:
        proc.terminate()
    proc.wait(timeout=10)
    proc.stdout.close()


def verify(url, label):
    opener = build_opener(ProxyHandler({}))

    def get(path):
        with opener.open(url + path, timeout=4) as response:
            return response.read().decode()

    health = json.loads(get("api/health"))
    require(health == {"status": "ok", "version": label[1:]}, "health check failed")
    rows = json.loads(get("api/scores?course=spm"))
    require(len(rows) == 6 and all(r["course"] == "spm" for r in rows), "course leak")
    require("慧学" in get(""), "home page failed")
    details = {"health": health, "spm_rows": len(rows)}
    if label.startswith("v2."):
        report = json.loads(get("api/report?course=spm"))
        require(report == dict(mean=75, count=5, absent=1, pass_rate=80, bins=[1, 1, 2, 1]), "report")
        require("移动课堂" in get("mobile"), "mobile page")
        require(len(json.loads(get("api/questions?course=net&q=tcp"))) == 1, "catalog")
        details.update(report=report, mobile=True, catalog=True)
    return details


def drill(root, current="v2.0.0", stable="v1.5.1"):
    history = []
    with tempfile.TemporaryDirectory() as tmp:
        for env in ["test", "production-simulation"]:
            path, info = install(root, current, Path(tmp) / env)
            proc, url = start(path)
            try:
                checks = verify(url, current)
                history.append(dict(environment=env, **info, checks=checks))
                if env == "test":
                    result = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"],
                                            cwd=path, capture_output=True, text=True, check=True)
                    history[-1]["suite"] = result.stderr.strip().splitlines()[-3:]
            finally:
                started = time.perf_counter()
                stop(proc)
        require(history[0]["sha256"] == history[1]["sha256"], "different builds")
        path, info = install(root, stable, Path(tmp) / "recovery")
        port = int(url.rstrip("/").rsplit(":", 1)[1])
        proc, restored = start(path, port)
        try:
            require(restored == url, "wrong endpoint")
            checks = verify(restored, stable)
            elapsed = time.perf_counter() - started
            history.append(dict(environment="rollback", **info, checks=checks))
        finally:
            stop(proc)
    return dict(finished_utc=datetime.now(timezone.utc).isoformat(), stages=history,
                rollback_seconds=round(elapsed, 3), limit_seconds=1800, passed=elapsed <= 1800)


if __name__ == "__main__":
    result = drill(Path(sys.argv[1]).resolve(), *sys.argv[2:])
    print(json.dumps(result, indent=2))
    sys.exit(0 if result["passed"] else 1)
