"""Test driver: navigate the real app pages without a console and without touching the real save.

Usage (from the project root, PYTHONPATH=.):
    python subtools/drive.py NAME --new [--from-save PATH]   start a session (fresh state or copy of a save)
    python subtools/drive.py NAME in1 in2 ...                 append inputs, print the resulting page
    python subtools/drive.py NAME --trace in1 in2 ...         print every page on the way
    python subtools/drive.py NAME --show                      show the current page again
    python subtools/drive.py NAME --undo [N]                  drop the last N inputs (default 1)
    python subtools/drive.py NAME --history                   list all inputs so far
    python subtools/drive.py NAME --python "code"             run code in the state after replay (e.g. print(localdata.score))
    python subtools/drive.py NAME --end                       delete the session

The session is stored as an input list; every call REPLAYS it from the start with a fixed random seed on a throwaway
copy of the template save. Nothing is ever written to the real save_data.yml (saving is disabled).
An empty input is written as "" (two quote characters) or "<enter>".
"""
import builtins, io, os, random, re, shutil, sys, tempfile, json, contextlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.chdir(ROOT)
SESS_DIR = os.path.join(tempfile.gettempdir(), "gbr_drive_sessions")
ANSI = re.compile(r"\x1b\[[0-9;]*m")


class OutOfInputs(BaseException):
    pass


def run(inputs, trace=False, pycode=None, strip=True):
    """Replay `inputs`; returns (page_id, page_text, trace_list)."""
    sandbox = tempfile.mkdtemp(prefix="gbr_sb_")
    tpl = os.path.join(SESS_DIR, "TEMPLATE")
    try:
        # throwaway save location, filled from the session template if there is one
        os.environ["GBR_DRIVE_SANDBOX"] = sandbox
        import localdata, functions
        functions.SAVE_FILE = os.path.join(sandbox, "save_data.yml")
        functions.SAVE_BACKUP_FILE = os.path.join(sandbox, "save_data.yml.bak")
        if os.path.exists(tpl):
            shutil.copy(tpl, functions.SAVE_FILE)
        functions.save_localdata_to_file = lambda *a, **k: True
        functions.flush_saves = lambda *a, **k: None
        random.seed(1234)

        import pages
        from Prompt import prompting
        from utils import text_list
        import Prompt.userInput.recieveInput as ri

        os.system = lambda *a, **k: 0
        queue = list(inputs)
        buf = io.StringIO()
        marks = []          # (page_id, offset where that page's text started)
        state = {"page": None}

        def fake_input(msg=""):
            text = buf.getvalue()
            marks.append((state["page"], text))
            buf.seek(0); buf.truncate()
            if not queue:
                raise OutOfInputs()
            v = queue.pop(0)
            return "" if v in ('""', "<enter>") else v
        builtins.input = fake_input

        prompts_list = {k: prompting.Prompt(k, v["cons_prompt"], v["input_handler"], v["extra_conditions"])
                        for k, v in pages.console_prompts.items()}
        ph = prompting.PromptHandler()
        ph.debug_mode = True            # no 'cls'
        cur = pages.initial_page_id
        last_text = ""
        try:
            with contextlib.redirect_stdout(buf):
                while cur != "quit":
                    ll = text_list.refresh_width()
                    if cur in pages.string_messages:
                        prompts_list[cur].console_prompt.update_message_text(pages.string_messages[cur]())
                    ph.set_current_prompt(prompts_list[cur], ll)
                    state["page"] = cur
                    def refresh(pid=cur):
                        l = text_list.refresh_width()
                        if pid in pages.string_messages:
                            prompts_list[pid].console_prompt.update_message_text(pages.string_messages[pid]())
                        ph.set_current_prompt(prompts_list[pid], l)
                    ph.refresh_callback = refresh
                    ph.run_current_prompt()
                    cur = ph.read_requested_next_prompt_id()
                    ph.reset_requested_next_prompt_id()
        except OutOfInputs:
            pass
        page_id, page_text = marks[-1] if marks else (None, "")
        if strip:
            page_text = ANSI.sub("", page_text)
        tr = []
        if trace:
            for pid, txt in marks:
                tr.append((pid, ANSI.sub("", txt) if strip else txt))
        if pycode:
            ns = {"localdata": localdata, "functions": functions, "pages": pages}
            exec(pycode, ns)
        return page_id, page_text, tr
    finally:
        shutil.rmtree(sandbox, ignore_errors=True)


def main(argv):
    if len(argv) < 2:
        print(__doc__); return 1
    name, args = argv[0], argv[1:]
    d = os.path.join(SESS_DIR, name)
    inp_file = os.path.join(d, "inputs.json")
    global SESS_DIR_CUR
    # per-session template path
    globals()["SESS_DIR"] = d     # TEMPLATE lives inside the session dir
    if args[0] == "--end":
        shutil.rmtree(d, ignore_errors=True); print("session deleted"); return 0
    if args[0] == "--new":
        shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
        if len(args) >= 3 and args[1] == "--from-save":
            shutil.copy(args[2], os.path.join(d, "TEMPLATE"))
        json.dump([], open(inp_file, "w"))
        args = args[1 + (2 if len(args) >= 3 and args[1] == "--from-save" else 0):]
        if not args:
            args = ["--show"]
    if not os.path.exists(inp_file):
        print("no session; start with --new"); return 1
    hist = json.load(open(inp_file))
    trace = False
    pycode = None
    if args and args[0] == "--trace":
        trace = True; args = args[1:]
    if args and args[0] == "--history":
        for i, h in enumerate(hist): print(i, repr(h))
        return 0
    if args and args[0] == "--undo":
        n = int(args[1]) if len(args) > 1 else 1
        hist = hist[:-n] if n else hist
        args = ["--show"]
    if args and args[0] == "--python":
        pycode = args[1]; args = ["--show"]
    if args and args[0] == "--show":
        args = []
    new = list(args)
    hist2 = hist + new
    pid, text, tr = run(hist2, trace=trace, pycode=pycode)
    json.dump(hist2, open(inp_file, "w"))
    if trace:
        for p, t in tr[len(hist):]:
            print(f"===== [{p}] =====\n{t}")
    else:
        print(f"===== [{pid}] =====\n{text}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
