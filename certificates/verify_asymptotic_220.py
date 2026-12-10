"""Verify the 220-component asymptotic rendezvous strategy.

Run without arguments for the bundled, standard-library check. To use Du's
upstream verifiers, supply the original submission ZIP or the extracted
asym_upper directory. Add --double to run both upstream checks or --swap to
check the single component relabeling.
"""
import argparse
from fractions import Fraction
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

BASE_SHA = "ea75b1da400c412010a7fc9ab7f91229a551a42584319e496a3323d0b20b1bba"
AUDIT_SHA = "0d876086e7433eb1030df7962a44e33f7cdcacae7fd00463925407428fcaa8e3"
PREFIX = "anc/proof/anc/asym_upper/"
COST_LOWER = Fraction("0.828454765683553383617358951247")
COST_UPPER = Fraction("0.828454765683553383617358951248")


def obtain(source, name, expected):
    if source.is_dir():
        data = (source / name).read_bytes()
    else:
        with ZipFile(source) as archive:
            data = archive.read(PREFIX + name)
    if sha256(data).hexdigest() != expected:
        raise ValueError(f"Unexpected SHA-256 for {name}")
    return data


def rebuild(base, patch):
    if patch["source_sha256"] != BASE_SHA:
        raise ValueError("Unexpected patch source")
    labels = list(base["word_masses"])
    fields = ("word_masses", "tail_history", "tail_waiting_history")
    entries = {field: {} for field in fields}
    for row in patch["rows"]:
        source = row["source"]
        if not 1 <= source <= len(labels):
            raise ValueError(f"Invalid source component {source}")
        word = labels[source - 1]
        chars = list(word)
        edits = row["edits"]
        assert len(edits) % 3 == 0
        for k in range(0, len(edits), 3):
            chars[int(edits[k:k + 2], 16)] = edits[k + 2]
        new_word = "".join(chars)
        assert new_word not in entries["word_masses"]
        entries["word_masses"][new_word] = row["mass"]
        for field in fields[1:]:
            entries[field][new_word] = base[field][word]
    return {**base, **entries}


def verify_swap(audit, policy):
    i = 143
    assert policy["masses"][i] == 14050364693228752
    original = policy["words"][i]
    revised = tuple({14: 26, 26: 14}.get(c, c) for c in original)
    h = policy["h"]
    scale = 10**40
    ex = audit.slot_powers(h, policy["length"], scale)
    lower = upper = 0
    for j, opponent in enumerate(policy["words"]):
        def pair(first, second):
            features = audit.prefix_features(first, second, h, ex, scale, policy["waiting_sites"])
            return audit.pair_tree(features, policy["coins"][i], policy["coins"][j],
                                   policy["sites"][i], policy["sites"][j], policy["depth"],
                                   policy["epochs"], policy["D"], ex[h], scale)
        old = pair(original, opponent)
        new = pair(revised, revised if j == i else opponent)
        multiplier = policy["masses"][i] * policy["masses"][j] * (1 if j == i else 2)
        lower += multiplier * (old[0] - new[1])
        upper += multiplier * (old[1] - new[0])
    denominator = scale * sum(policy["masses"])**2
    gain_low, gain_high = Fraction(lower, denominator), Fraction(upper, denominator)
    bound = Fraction("0.828459808205237729670730180473") - gain_low
    print("Cost decrease in", audit.decimal(gain_low, 30), audit.decimal(gain_high, 30, True))
    print("Improved upper bound", audit.decimal(bound, 30, True))
    assert gain_low > Fraction("0.000000008406416539245544729597")


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, nargs="?", help="original ZIP or extracted asym_upper directory")
    parser.add_argument("--swap", action="store_true")
    parser.add_argument("--double", action="store_true")
    parser.add_argument("--patch", type=Path, default=Path(__file__).with_name("asymptotic_patch.json"))
    args = parser.parse_args()
    if args.source is None:
        if args.swap or args.double:
            parser.error("--swap and --double require the original ZIP or extracted asym_upper directory")
        import verify_asymptotic as bundled
        bundled.set_precision(40)
        patch = json.loads(args.patch.read_text())
        law = rebuild(bundled.published_law(), patch)
        components, masses = bundled.decode_law(law)
        assert len(components) == 220
        low, high = bundled.law_cost(components, masses)
        assert COST_LOWER <= Fraction(low, bundled.UNIT) <= Fraction(high, bundled.UNIT) <= COST_UPPER
        print(f"{len(components)} components")
        # Scale the integer enclosure to the same outward-rounded 30 digits as Du's audits.
        step = bundled.UNIT // 10**30
        print(f"Bundled interval 0.{low // step:030d} 0.{bundled.ceildiv(high, step):030d}")
        return
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        audit_file = folder / "verify_strategy.py"
        audit_file.write_bytes(obtain(args.source, audit_file.name, AUDIT_SHA))
        spec = importlib.util.spec_from_file_location("upstream_auditor", audit_file)
        audit = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(audit)
        original = obtain(args.source, "best_law.json", BASE_SHA)
        policy_file = folder / "law.json"
        if args.swap:
            policy_file.write_bytes(original)
            verify_swap(audit, audit.read_policy(policy_file))
            return
        patch = json.loads(args.patch.read_text())
        law = rebuild(json.loads(original), patch)
        policy_file.write_text(json.dumps(law, separators=(",", ":")))
        policy = audit.read_policy(policy_file)
        lower, upper, _ = audit.primary(policy, digits=40)
        assert len(policy["words"]) == 220
        assert COST_LOWER <= lower <= upper <= COST_UPPER
        print(f"{len(policy['words'])} components", flush=True)
        print("Primary interval", audit.decimal(lower, 30), audit.decimal(upper, 30, True), flush=True)
        if args.double:
            other_low, other_high, _ = audit.independent(policy, digits=40)
            print("Independent interval", audit.decimal(other_low, 30),
                  audit.decimal(other_high, 30, True), flush=True)
            assert COST_LOWER <= other_low <= other_high <= COST_UPPER
            assert max(lower, other_low) <= min(upper, other_high)


if __name__ == "__main__":
    main()
