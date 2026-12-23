# Preface

*Published edition, 23 December 2026. All rights reserved; see RIGHTS.md.*


*Author: Kevin Knapp.*

This book grew from a practical engineering question: when the ability to produce software changes increases, how can the rest of the delivery system turn that capability into useful outcomes?

The immediate subjects of the investigation were CI/CD pipelines, GitHub Actions, qualification practices and the use of AI-assisted and agentic engineering. But a list of pipeline optimizations would have been an inadequate answer. The more consequential problems involve the relationship between evidence and decisions: whether a check actually tests the intended property, whether an optimization preserves the relevant obligations, whether evidence still applies after a change, and whether an apparently successful operation accomplished its purpose.

The book therefore treats accelerated development, delivery and deployment as distinct subjects within a wider engineering system. Their relationship is not assumed to be favorable or unfavorable. Additional development capacity can be valuable. So can faster verification, simpler procedures and more reliable deployment. The task is to identify the conditions under which those improvements help, the conditions under which they merely move the bottleneck, and the evidence needed to distinguish the two.

## What this book is intended to accomplish

The aim is to develop transferable engineering judgment. The reader should be able to investigate a delivery problem, formulate a defensible explanation, identify a suitable control or simpler alternative, and determine whether that intervention actually works. The material should be useful both to an engineer reviewing a single workflow and to a technical leader considering a broader change in delivery architecture.

This is not a catalog of mandatory checks or a prescription for how every CI/CD system should be organized. Different products, environments and organizations face different obligations. A technique that is useful in one setting may be unnecessary, insufficient or unavailable in another. The book will identify those distinctions rather than conceal them behind a universal recommendation.

The final chapter illustrates how to evaluate engineering mechanisms, including mechanisms designed by their evaluators. A simpler mechanism may be preferable when it preserves the necessary assurance at a defensibly lower cost. Incomplete evidence warrants a conditional conclusion.

## How the material was developed

The ten research chapters combine analytical models, source inspection, historical records, executable experiments, counterexamples and published research. The reader-facing book reorganizes that material into a sequence of problems, explanations, worked examples and decisions. The underlying research records are retained so that important claims can be traced back to their sources, including the limitations and adverse findings.

This distinction between research and exposition is important. A clearer explanation is not a new experiment, and an instructional example is not an observed production incident. Some research questions remain unresolved, particularly those requiring independent evaluators, representative populations, native-host validation, longitudinal outcomes or complete lifecycle cost measurements. Where the available evidence does not establish an answer, the book will state that limitation and explain why it matters.

## The audience

The book is intended for software engineers, technical leads, DevOps and SRE practitioners, and engineering managers with a basic understanding of source control and automated verification. It is also relevant to those designing systems in which AI agents contribute to implementation, review or qualification.

The mathematical material is included to make assumptions and tradeoffs explicit. It is introduced through concrete examples and is not intended to require specialist mathematical training. The practical exercises ask the reader to make decisions, test explanations and interpret evidence, rather than simply memorize terminology.

## Authorship and disclosure

Kevin Knapp is the human author and has approved the attribution and disclosure direction for this edition. AI systems contributed to investigation, experimentation, drafting, editorial review and separate cross-model adversarial review. These activities do not constitute human peer review. The author has a development interest in engineering advisory controls. Chapter 10 presents an author-side evaluation of an anonymized engineering control, including original historical observations, experimental findings and constructed methodological illustrations. That interest remains relevant to the selection and presentation of the method; it is not an independent comparative endorsement. No qualified human technical or editorial peer review has occurred. Before publication, separate agent reviews gave independent technical, editorial, accessibility and disclosure acceptance, with recorded dispositions and resolution of material findings; an agent review is not human peer review. No contributed foreword is included in this edition.

## Protected subjects and disclosure limits

All studied case subjects are protected, including author-owned and third-party projects, public and private repositories, their organizations, maintainers, customers, partners, contributors and case-specific product implementations. The author's approved attribution and ordinary scholarly attribution are not protected case identities. This edition reduces direct and indirect disclosure, but attribution can narrow the candidate set and a knowledgeable reader may infer associations. It does not guarantee anonymity. Public-record availability is not consent. The disclosure basis for the retained case observations is anonymization: case identities and source locators are withheld, and the author decided on 16 December 2026 that anonymized case studies are published on that basis without separate permission. No consent is asserted. No individual-level observations are intentionally included.

## Rights and publication status

The manuscript prose, figures and other unlicensed material are all rights reserved. Only the executable source paths expressly listed in the repository's [MIT license inventory](../../../LICENSES/MIT-files.txt) are MIT licensed; see [rights and licensing](../../../RIGHTS.md). Publication of this edition does not grant any additional license or redistribution permission. Rights in third-party material remain with their respective holders; scholarly citation does not establish permission or ownership. The first edition was published on 16 December 2026 on the author's authorization, after a separate agent review of the exact published package. This edition, of 23 December 2026, adds the fuzzing section of Chapter 1, which that review did not cover. An agent review is not human peer review.

## About this edition

This attributed edition removes identifying case material and keeps original source evidence in restricted custody. The reported historical chapter experiment campaigns cannot be independently reproduced from this edition alone; the five offline laboratories are separate instructional fixtures, and the constructed experiments retained under `proofs/` at the repository root reproduce their own retained outputs. Constructed examples are distinguished from empirical results. Scholarly literature and general platform documentation retain appropriate attribution. After scoped citation appraisal, the items it had left unverified were checked against primary sources where those could be reached; the bibliography states the limits. This is not a comprehensive full-text claim audit, independent replication or human peer review.

As the research develops, new findings may change particular explanations or recommendations. Such changes should be documented and reconciled with the original evidence, rather than silently overwrite it.

The guiding ambition is straightforward: make software delivery faster where speed creates value, make its evidence more trustworthy where confidence is needed, and recognize the difference between the two.

[Introduction](introduction.md) · [Contents](../README.md)
