#!/usr/bin/env python3
"""Independent SSTIM draft example; metadata only, no playback or patient data.
Source: Gomez-Lombardi et al. (2026), doi:10.1098/rspb.2025.1857;
data: doi:10.5061/dryad.t76hdr8dm. Based on the abstract and repository
summary, not downloaded participant files or a complete protocol replication.
Core vocabulary pattern: SSTIM 0.21.0, public plugin skill example.
"""
import argparse
import json
import math

PAPER = "https://doi.org/10.1098/rspb.2025.1857"
DATA = "https://doi.org/10.5061/dryad.t76hdr8dm"
LABELS = {
    "theta": "Individual theta-frequency clicks",
    "theta-faster": "Slightly faster than individual theta-frequency clicks",
    "fixed": "Fixed 2 Hz click control",
    "nonrhythmic": "Non-rhythmic control",
}


def positive(value, name):
    if value is not None and (not math.isfinite(value) or value <= 0):
        raise ValueError(f"{name} must be finite and positive")
    return value


def record(condition, theta=None, faster=None, duration=None):
    if condition not in LABELS:
        raise ValueError("unknown condition")
    for value, name in [(theta, "theta"), (faster, "faster"), (duration, "duration")]:
        positive(value, name)
    if theta is not None and faster is not None and faster <= theta:
        raise ValueError("faster frequency must exceed theta frequency")
    rate = {"theta": theta, "theta-faster": faster, "fixed": 2.0,
            "nonrhythmic": None}[condition]
    return {
        "study": PAPER, "dataset": DATA, "condition": condition,
        "description": LABELS[condition], "modality": "auditory",
        "planned_click_repetition_hz": rate,
        "rate_provenance": ("published fixed rate" if condition == "fixed"
                            else "caller-supplied; unverified" if rate is not None
                            else "not specified / not periodic"),
        "reported_approx_duration_range_s": [1.7, 3.2],
        "caller_supplied_planned_duration_s": duration,
        "measured_delivery_onset_s": None,
        "measured_click_repetition_hz": None,
        "measured_sound_level": None,
        "measurement_status": "not supplied",
        "notes": "No carrier frequency, sound level, click waveform, actual event timing, EEG outcome or efficacy inferred.",
    }


def turtle(item):
    rate = item["planned_click_repetition_hz"]
    duration = item["caller_supplied_planned_duration_s"]
    if rate is None or duration is None:
        raise ValueError("RDF requires a periodic condition, explicit rate and planned duration")
    positive(rate, "rate")
    positive(duration, "duration")
    # Only canonical terms from the published SSTIM 0.21.0 Core example.
    # Click repetition is NOT a carrier; no carrier is asserted.
    label = json.dumps(item["description"], ensure_ascii=False)
    return f'''# Draft, not an author-approved or SHACL-validated study representation.
@prefix sstim: <https://w3id.org/sstim#> .
@prefix sstim-ex: <https://w3id.org/sstim/exposure#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix dct: <http://purl.org/dc/terms/> .
@prefix ex: <https://example.org/prado-ras/> .

ex:trial a sstim:StimulusSpecification ;
    rdfs:label {label} ;
    dct:source <{PAPER}>, <{DATA}> ;
    sstim:stimulusRegime "determinate" ;
    sstim:hasSignal ex:signal ;
    sstim:hasStimulusChannel ex:audio .
ex:signal a sstim:StimulationSignal ;
    rdfs:label "Planned click repetition rate" ;
    sstim:hzMin {rate:.12g} ; sstim:hzMax {rate:.12g} .
ex:audio a sstim-ex:StimulusChannel ;
    rdfs:label "Auditory channel, delivery details unspecified" ;
    sstim:channelDurationSeconds {duration:.12g} ;
    sstim:hasSignalRendering ex:rendering .
ex:rendering a sstim:SignalRendering ;
    rdfs:label "Click rendering; waveform unspecified" ;
    sstim:rendersSignal ex:signal .
'''


def self_test():
    assert record("fixed")["planned_click_repetition_hz"] == 2
    assert record("theta")["planned_click_repetition_hz"] is None
    assert record("nonrhythmic")["planned_click_repetition_hz"] is None
    assert record("theta-faster", theta=5, faster=6)["planned_click_repetition_hz"] == 6
    assert all(record(c)["measured_click_repetition_hz"] is None for c in LABELS)
    rdf = turtle(record("fixed", duration=2.0))
    assert "sstim:renderingCarrierHz" not in rdf
    for fn in (lambda: record("theta", theta=float("nan")),
               lambda: record("theta-faster", theta=6, faster=5),
               lambda: turtle(record("fixed")),
               lambda: turtle(record("nonrhythmic", duration=2.0))):
        try:
            fn()
        except ValueError:
            pass
        else:
            raise AssertionError("invalid or incomplete input accepted")
    print("10 checks passed; these are program checks, not SSTIM conformance.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--condition", choices=LABELS)
    parser.add_argument("--theta", type=float)
    parser.add_argument("--faster", type=float)
    parser.add_argument("--duration", type=float)
    parser.add_argument("--turtle", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return
    if args.turtle and not args.condition:
        parser.error("--turtle needs --condition")
    try:
        if args.condition:
            item = record(args.condition, args.theta, args.faster, args.duration)
            print(turtle(item) if args.turtle else json.dumps(item, indent=2))
        else:
            print(json.dumps([record(c, args.theta, args.faster, args.duration)
                              for c in LABELS], indent=2))
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
