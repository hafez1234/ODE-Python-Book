"""
check_all.py — يشغّل كل برامج المستودع وحلول التمارين (واختيارياً الدفاتر) ويتأكد أنها تعمل دون أخطاء.
Runs every program, every exercise solution and (optionally) every notebook; exits with code 1 on any failure.

الاستخدام / Usage (من جذر المستودع):
    python check_all.py               # البرامج والحلول
    python check_all.py --notebooks   # والدفاتر أيضاً (يتطلب nbclient و ipykernel)
"""
import glob, os, subprocess, sys, time

ROOT = os.path.dirname(os.path.abspath(__file__))
ENV = dict(os.environ, MPLBACKEND="Agg", PYTHONWARNINGS="ignore", PYTHONIOENCODING="utf-8")
TIMEOUT = 300


def run(script, cwd):
    t = time.time()
    try:
        r = subprocess.run([sys.executable, script], cwd=cwd, env=ENV, capture_output=True,
                           text=True, timeout=TIMEOUT)
        ok, err = r.returncode == 0, r.stderr.strip().splitlines()[-1:] if r.returncode else []
    except subprocess.TimeoutExpired:
        ok, err = False, [f"timeout after {TIMEOUT} s"]
    return ok, time.time() - t, err


def main():
    failures, count = [], 0
    # البرامج تُشغَّل من داخل programs/ ليُقرأ ملف التنسيق matplotlibrc
    programs = os.path.join(ROOT, "programs")
    for path in sorted(glob.glob(os.path.join(programs, "ch*", "*.py"))):
        rel = os.path.relpath(path, programs)
        ok, dt, err = run(rel, programs)
        count += 1
        print(f"{'OK ' if ok else 'FAIL'} programs/{rel}  ({dt:.1f}s)", *err)
        if not ok:
            failures.append("programs/" + rel)
    for path in sorted(glob.glob(os.path.join(ROOT, "solutions", "ch*", "*.py"))):
        ok, dt, err = run(path, os.path.dirname(path))
        count += 1
        rel = os.path.relpath(path, ROOT)
        print(f"{'OK ' if ok else 'FAIL'} {rel}  ({dt:.1f}s)", *err)
        if not ok:
            failures.append(rel)
    if "--notebooks" in sys.argv:
        import nbformat
        from nbclient import NotebookClient
        for path in sorted(glob.glob(os.path.join(ROOT, "notebooks", "*.ipynb"))):
            nb = nbformat.read(path, as_version=4)
            t = time.time()
            try:
                NotebookClient(nb, timeout=TIMEOUT, kernel_name="python3",
                               resources={"metadata": {"path": os.path.dirname(path)}}).execute()
                ok, err = True, []
            except Exception as e:                      # noqa: BLE001
                ok, err = False, [str(e).strip().splitlines()[-1][:200]]
            count += 1
            rel = os.path.relpath(path, ROOT)
            print(f"{'OK ' if ok else 'FAIL'} {rel}  ({time.time() - t:.1f}s)", *err)
            if not ok:
                failures.append(rel)
    print(f"\n{count - len(failures)}/{count} ran successfully")
    for f in failures:
        print("  failed:", f)
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
