To run the discovery in measure performance:

Setup venv and download deps:
```bash
.venv/bin/activate
pip install -r requirements.txt
```

Then in one terminal:
```bash
mkfifo q
cat q > /dev/null
# and leave it running so the discovery can connect and send message to it
```

And in another terminal:
```bash
export TEST_RUN_PIPE=$PWD/q
# to test installed version of the extension
export PYTHONPATH=~/.vscode/extensions/ms-python.python-2026.4.0-linux-x64/python_files 
# or to test the patched version
export PYTHONPATH=~/git/vscode-python/python_files

py-spy record -o spy.svg -- .venv/bin/python -m pytest -p vscode_pytest --collect-only tests
```

With current latest published version of the extension (2026.4.0) this will produce report similar to [spy_before.svg](./spy_before.svg)
which shows majority of time is spent in `process_parameterized_test (vscode_pytest/__init__.py:667)`.
```py
    if test_node not in function_test_node["children"]:
        function_test_node["children"].append(test_node)
```

With the patch applied processing of the data takes almost no time compared to the collection phase done by pytest itself
as can be seen in [spy_after.svg](./spy_after.svg).