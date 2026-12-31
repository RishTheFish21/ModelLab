# Add a model to ModelLab

Keep each model’s code, releases, compatibility reports and issues in its own GitHub repository. Put weights in the corresponding Hugging Face repository. This index only needs a small metadata file.

1. Add setup instructions under an Install heading, the measurement conditions in `RESULTS.md` and local testing instructions in `CONTRIBUTING.md` in the model repository’s main branch.
2. Copy [models/muse.json](models/muse.json) under a new filename. Replace every field. Use `owner/repository` for both GitHub and Hugging Face. Use plain text for the remaining fields. Distinguish storage, startup headroom and measured peak memory. Label the workload and any draft model used for timing. If a measurement is missing, state that explicitly.
3. Run the local generator. It uses Python’s standard library and leaves model repositories untouched.

```sh
python3 catalog.py
python3 catalog.py --check
git diff -- README.md
```

4. Check that the links work for the intended readers and that the visibility of each destination is appropriate. Commit the new JSON file and the regenerated README together. No submodules, model files, credentials or raw reports belong here.

For results or bugs with one model, use its own issue tracker. Open catalog issues for stale links and incorrect summaries.
