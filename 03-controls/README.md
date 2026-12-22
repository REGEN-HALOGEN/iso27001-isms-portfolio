# Statement of Applicability

**S01 · Clause 6.1.3 · Fictional decision record · 18 December 2026**  
Security Lead prepared the assessment. The CTO challenged the engineering and supplier boundaries. The CEO approved this revision in the management review.

**[Open all 93 decisions as a filterable CSV](applicability.csv)** · [Risk assessment](../02-risk/register.csv) · [Evidence extracts](../05-operations/evidence.md)

| Theme | Included | Excluded | Implemented | Partial |
|---|---:|---:|---:|---:|
| A.5 Organizational | 37 | 0 | 36 | 1 |
| A.6 People | 8 | 0 | 8 | 0 |
| A.7 Physical | 14 | 0 | 14 | 0 |
| A.8 Technological | 33 | 1 | 33 | 0 |
| **Total** | **92** | **1** | **91** | **1** |

## How to read a row

Start with the control number. The topic is a short original description. The reason identifies the exposure or boundary decision. Follow the risk IDs to the assessment, then check the named owner, measure and record. The treatment plan lists the key controls for each action. This register also includes supporting governance and operational controls. Role names in the registers denote the corresponding team lead unless the CEO or CTO is named. All necessary measures identified in this case fit the mappings shown. No additional standalone control was identified at this review.

**Implemented** means the owner reports the measure is operating in the simulation. **Partial** means a gap remains or retesting is pending. **N/A** means the underlying activity is absent. These are management assessments. The internal audit tests a sample. The evidence file contains simulated summaries, not a full evidence vault.

## Three decisions worth inspecting

- **A.5.22 is partial.** The mail supplier review was late. The report is now on file. The deputy escalation still requires two trials under [CA02](../06-assurance/corrective-actions.csv). R07 remains high.
- **A.5.18 is implemented after correction.** A local support account outlived its four-hour limit. The closure gate now checks both central and local accounts. An independent retest cleared CA01 on 15 December. The original finding remains in the audit report.
- **A.8.30 is excluded.** The company buys hosting and software components but commissions no product development. The CTO must revisit this decision before any external development engagement. Supplier, cloud, licence and component controls still apply.

The Security Lead reviews every decision quarterly, after material incidents or business changes, and before changing the scope. Retain the previous decision, rationale, owner approval and retest result. A control gap is never a reason to exclude it.
