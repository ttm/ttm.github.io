---
layout: article
title: "How can we describe personalized rhythmic auditory stimulation reproducibly?"
date: 2026-12-08 00:01:00 +0100
author: Renato Fabbri
lang: en
tags:
  - SSTIM
  - neuroscience
  - reproducibility
description: "A runnable Python example of source-linked experimental metadata, inspired by a published auditory stimulation study and the open SSTIM vocabulary."
permalink: /2026/12/08/personalized-auditory-stimulation-sstim-example.html
---

A stimulus description should make the difference between the intended intervention, its implementation, and what was actually measured explicit. In particular, a reported rhythmic frequency is not necessarily an audio carrier frequency.

A useful case is the study by Gómez-Lombardi and colleagues ([paper](https://doi.org/10.1098/rspb.2025.1857), [public data record](https://doi.org/10.5061/dryad.t76hdr8dm)). Its published description distinguishes clicks at individual theta frequency, clicks slightly faster than individual theta, a fixed 2 Hz click control, and a non-rhythmic control. These distinctions matter for reproducibility.

## Try the example

The [standalone Python example](https://github.com/ttm/ttm.github.io/blob/master/assets/sstim-examples/prado_ras_condition_audit.py) is an independent demonstration of the type of structured metadata researchers and software developers can exchange using [SSTIM](https://w3id.org/sstim). It is not an author-endorsed representation of the experiment, a reconstruction of participant-level data, or a clinical protocol.

Download the file from GitHub and run it with Python 3. Use its command-line help to inspect the available operations:

```sh
python prado_ras_condition_audit.py --help
python prado_ras_condition_audit.py --self-test
python prado_ras_condition_audit.py
# Illustrative duration supplied by the caller, not a recovered trial measurement:
python prado_ras_condition_audit.py --condition fixed --duration 2 --turtle
```

The example distinguishes source-supported facts from parameters that require explicit input. Unknown delivery details remain unknown instead of being silently assigned nominal values. No audio is played or generated.

The example passed ten program checks and RDF syntax parsing. Full conformance to the SSTIM SHACL profiles has not yet been established; syntactic validity is not semantic validation.

## Why use a shared vocabulary?

A shared representation could allow an independent research group to describe stimulus parameters, compare experimental conditions, document implementation differences, and retain provenance without having to adopt a particular stimulation application.

Explore [SSTIM Workbench](https://w3c-cg.github.io/sstim/) and the [open SSTIM repository](https://github.com/w3c-cg/sstim). BioSynCare is a separate application that provides structured sensory sessions for everyday use. Neither the study nor this example establishes clinical efficacy for BioSynCare.

**Disclosure:** I develop SSTIM and BioSynCare. This example is an independent demonstration, not a statement of the study authors' endorsement.
