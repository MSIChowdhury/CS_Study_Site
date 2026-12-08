/* Runs students' Python in the browser with Pyodide, inside a Web Worker so the page
   can stop an endless loop by terminating the worker. */
const PYODIDE = 'https://cdn.jsdelivr.net/pyodide/v0.26.4/full/';

// Each run gets fresh globals, its own stdin/stdout and an empty working folder,
// like running "python main.py" in a new temporary folder.
const RUNNER = `
import io, linecache, os, shutil, sys, tempfile, traceback

def _cs_run(src, stdin_text):
    out, err = io.StringIO(), io.StringIO()
    saved = sys.stdin, sys.stdout, sys.stderr
    here = os.getcwd()
    work = tempfile.mkdtemp(prefix="cs1342_")
    sys.stdin, sys.stdout, sys.stderr = io.StringIO(stdin_text), out, err
    os.chdir(work)
    # Lets tracebacks quote the student's line, as real Python does.
    linecache.cache["main.py"] = (len(src), None, src.splitlines(True), "main.py")
    try:
        exec(compile(src, "main.py", "exec"), {"__name__": "__main__", "__builtins__": __builtins__})
    except SystemExit as e:
        if e.code not in (None, 0):
            print(e.code, file=err)
    except BaseException as e:
        tb = None if isinstance(e, SyntaxError) else e.__traceback__.tb_next
        traceback.print_exception(type(e), e, tb, file=err)
    finally:
        sys.stdin, sys.stdout, sys.stderr = saved
        os.chdir(here)
        shutil.rmtree(work, ignore_errors=True)
    return out.getvalue()[:20000], err.getvalue()[-4000:]
`;

importScripts(PYODIDE + 'pyodide.js');
const ready = loadPyodide({ indexURL: PYODIDE }).then((py) => { py.runPython(RUNNER); return py; });

self.onmessage = async ({ data }) => {
  let py;
  try { py = await ready; } catch (e) {
    self.postMessage({ id: data.id, failed: true });
    return;
  }
  self.postMessage({ id: data.id, started: true });
  const res = py.globals.get('_cs_run')(data.code, data.stdin);
  const [stdout, stderr] = res.toJs();
  res.destroy();
  self.postMessage({ id: data.id, stdout, stderr, timeout: false, ok: !stderr });
};
