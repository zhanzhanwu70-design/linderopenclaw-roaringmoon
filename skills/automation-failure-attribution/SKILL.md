---
name: "automation-failure-attribution"
description: "Classify cron/automation failures from raw diagnostics: capacity vs quota vs DNS vs timeout, keep classes independent, test concurrency with a single-job run."
---

# Automation failure attribution

Triage scheduled-job (cron/automation) failures by evidence, not by the label the tool prints. Keep each failure class on its own line, and only then propose a fix.

## When to use

- A scheduled job reports the same failure for several days in a row.
- You are about to recommend a change (schedule shift, quota purchase, model switch, network fix) based on an error message.
- Two or more jobs fail in overlapping time windows and you suspect a shared cause.

## Steps

### 1. Read the raw error body, not the wrapper label

Open the job's run history and read the diagnostics entries of the failing run, not only the job's `error`/`summary` string. Wrapper labels are generic and can hide the actual error type.

- Extract the provider's raw error object (type, message, request id) and quote it verbatim.
- Record the run's token usage if the diagnostics expose it.
- Treat a wrapper label as a hypothesis to confirm, never as the finding.

### 2. Classify into independent lines

Assign the run to exactly one class from the raw body:

- capacity / server busy
- quota / plan limit reached
- name resolution or transport failure
- request timeout or agent abort (ran too long)
- session or context size limit

Then keep the classes separate. A fix for one class never transfers to another; do not bundle them into a single "do all of these" list.

### 3. Anchor each class to its own timeline

For each class, write down the exact death timestamps of the runs in that class, and compare them against an independent measurement of the suspected subsystem (link quality, resolver behaviour, provider latency) at those same times.

- If the suspected subsystem was healthy at the death time, that class has a different cause.
- Record which classes overlap in time and which do not.

### 4. Test the concurrency hypothesis with a single-job run

Before recommending any schedule change, test it: let exactly one job run alone in its slot and observe whether it still fails.

- Single job succeeds → concurrency was the factor; a stagger table is the fix.
- Single job still fails → staggering alone will not help; the provider side must recover or the route must change.

Do not recommend a specific stagger granularity before this observation exists.

### 5. Correct the record and re-check dependents

When a correction overturns an earlier claim:

- State the correction explicitly with the raw evidence that supports it.
- Re-check every downstream recommendation that depended on the wrong claim, including items already queued for approval.
- Note which earlier advice is downgraded and which stays, per class.

## Pitfalls

- A printed label like "rate limit reached" can wrap a capacity error; the provider's own error type is the only reliable signal.
- Two classes failing in the same morning are not evidence of one cause; compare death times.
- A job that runs long can be killed for running long, which looks like a provider failure in the summary.
- Long-lived scheduled sessions accumulate context and fail with a context-limit error; that is a fourth, separate class, and it is self-inflicted.
- Do not resend a message whose receipt says it was sent but whose reply wait failed; check whether the delivery flag is positive before retrying.

## Verification

Before reporting, confirm:

- Each failing run is assigned to a class, with its raw body quoted.
- Each class has its own death-time timeline and its own conclusion.
- The concurrency test has either been run or is explicitly labelled as pending.
- Every recommendation maps to exactly one class.
