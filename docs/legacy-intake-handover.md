# Legacy inbox intake handover (#8)

This source candidate places the foreground daemon under a single named systemd system service. The worker uses the existing intake database, receipt directory and Collab inbox. The existing watchdog and installer are retained for comparison. Installing the reference kit does not activate this unit.

## Before a release decision

The incumbent must match the service account, home, working directory, umask, log and directory modes, Python/SQLite version (UPDATE RETURNING needs SQLite 3.35+), filtered effective PATH and config overrides to the actual cron worker. Compare sensitive environment inputs privately by presence and equality without printing values. Verify the new launcher is installed at the exact ExecStart path and that the worker matches the reviewed digest. Preserve copies and digests of the installed worker, watchdog, crontab and PID files. No installation, termination or privilege is authorized by this document.

The combined watchdog also attempts to launch the optional provider on port 4416. Record its real listening process, user, boot ID and start ticks, verify provider readiness with the custodian, and obtain a qualified provider boot/recovery arrangement before disabling the watchdog. Neither this unit nor the launcher manages the listener. Keep the separate protected acquisition service and its grants outside this transition.

## Incumbent cutover with separate authority

* Immediately before cutover, take a consistent private query-only inventory of inbox high-water and unrepresented events, jobs by state, deliveries by state, external acknowledgement evidence, live workers with boot/start identities and children, current provider and all respawn triggers. A previous empty snapshot expires. Reconcile new work or unknown ownership before crossing the boundary.
* Preserve the existing intake SQLite database with a consistent online backup, including committed WAL data. Reopen the backup and verify integrity, watermarks and counts. Retain receipts and source evidence privately. Preserve any new Collab inputs. Record exact preimages, expected files and reversible operator steps.
* Under the incumbent's approved maintenance window, retire the two legacy watch invocations without disturbing the running provider. Recheck work, children and provider before any specifically authorized termination. After legacy workers are gone, check again for new durable input and ambiguous side effects. Start the qualified singleton only when observed state and backup agree with the expected transition and no previous acquirer or sender can still act. Hold if a worker respawns, if state is ambiguous or if the provider changes.
* Observe inside and across the old cron cadence. Require one unit-owned worker, correct descriptor trend, unchanged provider, ledger continuity, bounded hold reporting and a naturally authorized acquisition/delivery or explicit pending acceptance. A running job, sending delivery or delivery_unknown requires receipt reconciliation before replay.

## Rollback

The incumbent may stop an activated successor only under the applicable authority, after checking work and children. Retain advanced ledger state, held acknowledgements and all receipts. Restore verified file preimages offline. Do not restore the database over newer work, boot a second worker or re-enable the defective combined watchdog. Resume with at most one specifically qualified predecessor under a verified supervisor after reconciling its known descriptor and retry risks. If that predecessor is unsafe, leave intake paused and preserve new source events for the incumbent. Verify the provider separately throughout.
