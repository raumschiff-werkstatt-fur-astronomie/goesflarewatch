# Software releases

The user guide and the program on the lamp are versioned separately. A change to the guide does not publish a new program. A new program does not by itself change the guide.

## What a version number means

The Solar Flare Alert program uses a year and a month, written `YYYY.MM`. The number is the string `VERSION` in `micropython/version.py`. It is not the version of the external Wi-Fi library, and it is not the edition number of the user guide. The guide's Sphinx configuration still says `0.2`. That number belongs to the guide.

Two program releases are in the catalog:

| Version | What it is |
| --- | --- |
| 2025.03 | The program on the lamps as sold. Setup uses the external Wi-Fi library. The lamp's own network is named WifiManager. The user guide describes this behavior. |
| 2026.11 | The current program. The lamp provides its own setup page. A phone joins the network named Solar Flare Alert and chooses the home network there. The password stays on the lamp. A sold lamp runs this program only after it is installed. |

## Documentation for each version

The hardware chapters are one guide. Assembly of the white, workshop, and green lamps does not change when the program changes, so those chapters are not copied per version.

A page that tells an owner what to do is kept for each program version that changes those steps. Wi-Fi setup is the page that differs today. The owner does not choose a version number. The guide asks which network name the phone shows:

- **WifiManager** means 2025.03. That is the procedure in the published guide, and it stays the default on Read the Docs while sold lamps still run that program.
- **Solar Flare Alert** means 2026.11. That procedure is a separate section of the same guide. It is not a second website.

The Sphinx edition number stays independent of `YYYY.MM`. A git tag `vYYYY.MM` is the frozen snapshot of the guide as it was for that program. Activate that tag on Read the Docs when a snapshot has to remain available. The default shown to readers stays 2025.03 until new lamps ship with a newer program. The catalog entry marked latest can be newer than that default. A documentation edit does not create a program release. A program release gets a guide change only when an owner would do something different.

The public setup site installs the catalog entry marked latest. At present that entry is 2026.11. The site is updated when `tools/` changes on `master`. The page does not open the lamp from the browser. Installation is done by `python3 tools/lamp_setup.py install`, with the lamp on a data USB cable.

## Where the next change is made

Edit the program in `micropython/`. That directory now holds the 2026.11 program: `version.py`, `wifi_setup.py`, and `solar_flare_alert.py`.

`wifi_manager.py` is an external library. It remains in the tree because the 2025.03 program calls it. A release never copies it.

`firmware/` is a separate image. It is not published by the steps below, and it does not replace the catalog.

## Make the next release

1. Set `VERSION` in `micropython/version.py` to the new year and month. Use a month that is not already a directory under `tools/versions/`.
2. Commit that program. The freeze refuses uncommitted changes in the files it copies.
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

The tag `v2027.01` must name a commit that already contains that catalog entry. GitHub then opens a release whose text is the English note followed by the German note. Pushing the catalog commit to `master` updates the public setup site.

To mark the two releases that are already in the catalog, tag the current `master` once the catalog commit is the one you want to name:

```bash
git tag -a v2025.03 -m "Solar Flare Alert 2025.03"
git tag -a v2026.11 -m "Solar Flare Alert 2026.11"
git push origin v2025.03 v2026.11
```

Tag `v2026.11` second if both are pushed together, so that GitHub keeps 2026.11 as the latest release. If a tag is pushed on its own, the workflow reads the catalog and sets the latest flag from that entry.
