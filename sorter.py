from pathlib import Path

chemin = Path(__file__).parent / "prenoms.txt"
file_output = chemin.parent / "prenoms_tries.txt"
text = chemin.read_text(encoding="utf-8").splitlines()
prenoms = [p.strip(" ,.") for f in text for p in f.split(" ") if p != ""]
file_output.write_text("\n".join(sorted(prenoms)), encoding="utf-8")
