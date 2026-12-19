# Zgredek | Inputs

Run each UTF-8 case separately with the supplied analyze-architecture skill. The rows with IDs are the entire evidence for that case. No external documents or system access are needed.

1. Unpack skill.zip. Open the skill and its two references in an assistant that can read local files, or provide their text in the conversation.
2. Start a new conversation for each case. Supply one file from cases/ and the request below. Keep the results archive closed.
3. Save the returned Markdown under the matching case letter. Compare it with the review criteria in the results archive only after generation.

## Request to copy

Use Zgredek's analyze-architecture skill and its supplied references. Assess the attached case for a solution architect preparing a first decision review. Use only its numbered statements as evidence. Return the assessment in English as Markdown, in the specified format. Do not execute changes or contact any service.

## Origin

A and B adapt the two training requests in the public Forum Architektów IT 2026 workshop. Source IDs have been added and teaching notes removed. C is a synthetic adaptation of Architecture Lab's invoice-correction scenario. The fictional request, model details and controls were added for testing. All three are independent.

## Featured case D · Pupilia

Start with [the pickup request](cases/D.md) and the request above. Once the brief is complete, supply [the extra questions](probes.md) in the same conversation. Save the separate table as decisions.md. See the [source map](sources.md) for the distinction between current operations, desired behavior and proposed rules. These short case summaries contain no interview transcripts or live data.
