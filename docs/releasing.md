# Releases

A release is one version, written `YYYY.MM`. That number is the program and the user guide together. The string `VERSION` in `micropython/version.py` and `release` in `docs/conf.py` must be the same. A tag `vYYYY.MM` is refused when they differ. There is no separate documentation edition.

The hardware chapters stay in the same guide. They are not copied into a second book. What changes from one release to the next is the program, and any page that tells an owner to do something different. The tag freezes both.

| Version | Program and guide |
| --- | --- |
| 2025.03 | The lamps as sold. The lamp's network is named WifiManager. The guide in the tag `v2025.03` describes that network. |
| 2026.11 | The lamp's own setup page. The phone joins the network named Solar Flare Alert. The guide in the tag `v2026.11` describes that network. |

Read the Docs builds one documentation version from each tag. The version name is the tag, `v2025.03` and `v2026.11`. Activate both tags in the Read the Docs project. The GitHub release that carries the tag is the same release: its text names the program and says that the guide in that tag has the same number.

The public setup site installs the catalog entry marked latest. At present that entry is 2026.11. The site is updated when `tools/` changes on `master`. The page does not open the lamp from the browser. Installation is done by `python3 tools/lamp_setup.py install`, with the lamp on a data USB cable.

## Where the next change is made

Edit the program in `micropython/`. That directory now holds the 2026.11 program: `version.py`, `wifi_setup.py`, and `solar_flare_alert.py`.

`wifi_manager.py` is an external library. It remains in the tree because the 2025.03 program calls it. A release never copies it.

`firmware/` is a separate image. It is not published by the steps below, and it does not replace the catalog.

## Make the next release

1. Set `VERSION` in `micropython/version.py` and `release` in `docs/conf.py` to the new year and month. Use a month that is not already a directory under `tools/versions/`. Update the guide so that it describes this program.
2. Commit the program and the guide together. The freeze refuses uncommitted changes in the program files it copies.
3. Freeze the catalog entry. Replace the two notes with one sentence each:

```bash
python3 tools/cut_release.py 2027.01 \
  --note-en "One sentence on what an owner will notice." \
  --note-de "Ein Satz dazu, was Sie bemerken."
```

4. Run the checks:

```bash
python3 -m unittest tests/test_cut_release.py tests/test_pack_lamp_site.py tests/test_lamp_setup.py tests/test_wifi_setup.py
```

5. Commit `tools/versions.json` and `tools/versions/2027.01/`.
6. Tag that commit and push the tag:

```bash
git tag -a v2027.01 -m "Solar Flare Alert 2027.01"
git push origin v2027.01
```

The tag names a commit that already contains that catalog entry and a guide whose `release` is the same number. GitHub then opens one release for that tag. The text is the English note, the German note, and a statement that the guide in the tag has the same version. Pushing the catalog commit to `master` updates the public setup site.

`v2025.03` is the first release. `v2026.11` is the second. They are not two tags on one commit, because each commit's guide can name only one version.
