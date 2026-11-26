# EduLLM-Eval: Results and Conclusions

## 1. Executive Summary

EduLLM-Eval is a small-scale, reproducible experiment designed to
explore whether prompt design can influence the accuracy and consistency
of large language model (LLM)-based assessments of students'
mathematical reasoning.

The experiment compared two prompting conditions using the same model,
Gemini 3.5 Flash Lite, and a synthetic dataset of 15 student responses
to mathematical problems. Each response was evaluated three times under
each condition, resulting in 90 evaluations.

Condition A used general scoring instructions and a four-level scoring
scale. Condition B used the same general instructions supplemented by an
explicit scoring rubric with descriptions of each level and additional
evaluation guidelines.

Descriptively, Condition B performed better than Condition A on mean
absolute error, exact agreement, and quadratic weighted Cohen's kappa.
It also showed no observed run-to-run variation in this experiment.
However, the item-level analysis revealed that rubric-based prompting
did not prevent all evaluation errors. In particular, the model failed
to detect an arithmetic inconsistency in one response, while another
item exposed ambiguity in the operational definitions of the lowest
scoring levels.

These findings are exploratory. The small synthetic dataset, limited
number of repeated evaluations, and absence of human-annotated
real-world responses prevent broad conclusions about model performance
in authentic educational settings.

## 2. Research Objective

The project addressed the following research question:

> **Can prompt design influence the accuracy and consistency of
> LLM-based scoring of students' mathematical reasoning responses?**

The experiment focused on two related aspects of model performance:

-   **Accuracy:** the degree to which model-assigned scores agree with
    the reference scores.
-   **Consistency:** the extent to which the model assigns the same
    score when evaluating the same response repeatedly under the same
    condition.

The purpose was not to validate an automated educational assessment
system, but to examine how different prompting approaches affect model
outputs in a controlled demonstration.

## 3. Experimental Design

### 3.1 Dataset

The experiment used a synthetic dataset containing 15 student responses
to mathematical reasoning problems. Each item included:

-   A mathematical problem.
-   A hypothetical student response.
-   A reference score on a four-level scale (0--3).
-   A reference justification explaining the assigned score.

The reference scores and justifications were created for this project.
They are illustrative annotations, not scores produced by teachers or
validated educational assessment data.

### 3.2 Experimental conditions

Both conditions used the same model and the same underlying evaluation
task. The difference was the level of detail provided in the scoring
instructions.

-   **Condition A --- General scoring prompt:** The model received
    general instructions to evaluate the mathematical reasoning
    demonstrated in the response, together with brief descriptions of
    the four scoring levels (0--3).
-   **Condition B --- Rubric-based scoring prompt:** The model received
    the same general instructions, supplemented by an explicit scoring
    rubric. The rubric provided descriptions for each scoring level and
    additional evaluation guidelines, such as prioritising demonstrated
    reasoning over the final answer alone.

The comparison therefore examined the effect of adding a more explicit
rubric to the prompt, rather than comparing different models.

### 3.3 Model and evaluation procedure

The experiment used Gemini 3.5 Flash Lite through the Gemini API. Each
of the 15 items was evaluated three times under each condition:

  Experimental component                          Description
  --------------------------------------------- -------------
  Dataset items                                            15
  Scoring conditions                                        2
  Repeated evaluations per item and condition               3
  Total evaluations                                        90
  Score range                                            0--3

The model returned structured outputs containing a numerical score, a
justification, identified strengths, and identified errors. Results were
stored in CSV and JSONL formats to support subsequent analysis.

### 3.4 Evaluation metrics

The following metrics were used:

-   **Mean Absolute Error (MAE):** average absolute difference between
    model scores and reference scores. Lower values indicate smaller
    scoring errors.
-   **Exact Agreement:** proportion of evaluations in which the model
    score exactly matched the reference score. Higher values indicate
    greater agreement.
-   **Adjacent Agreement:** proportion of evaluations in which the model
    score differed from the reference by no more than one point.
-   **Quadratic Weighted Cohen's Kappa:** an agreement statistic that
    accounts for the ordinal nature of the scoring scale and penalises
    larger disagreements more heavily.
-   **Run-to-run Variability:** average within-item standard deviation
    of model scores across the three repeated evaluations. Lower values
    indicate greater observed consistency.

All metrics are reported descriptively. In particular, the repeated
evaluations of the same 15 items should not be treated as independent
observations for inferential statistical testing.

## 4. Overall Results

The table below summarises the results for both experimental conditions.

  Metric                               Condition A   Condition B
  ---------------------------------- ------------- -------------
  Mean Absolute Error (MAE)                 0.1778        0.1333
  Exact Agreement                           82.22%        86.67%
  Adjacent Agreement                       100.00%       100.00%
  Quadratic Weighted Cohen's Kappa          0.9336        0.9493
  Run-to-run Variability                    0.0770        0.0000

Condition B showed a lower MAE and higher exact agreement and weighted
kappa than Condition A. Adjacent agreement was 100% in both conditions,
meaning that all model scores were within one point of their
corresponding reference scores.

The observed run-to-run variability was also lower in Condition B. In
this dataset and under these experimental settings, the three
evaluations of each item under Condition B produced identical scores.
Condition A showed a small amount of variation.

Overall, the descriptive results favour Condition B across the metrics
that distinguish between the conditions. Nevertheless, the differences
are modest, and the results should not be interpreted as evidence of
statistically significant or generalisable superiority.

## 5. Item-Level Analysis

The item-level analysis helped identify cases that were hidden by the
aggregate metrics and provided examples of how the model interpreted
student responses.

### 5.1 Cases in which rubric-based prompting showed a benefit

**M06 --- Equal sharing**

The student answered that each friend would receive five cookies when 24
cookies were shared equally among four friends. Condition A produced
scores that varied across repeated evaluations, whereas Condition B
consistently assigned the reference score of 1.

This suggests that the explicit rubric may have helped stabilise the
classification. However, the student's response did not show the
calculation, so the model's interpretation that the student was
attempting division remains an inference rather than directly
demonstrated reasoning.

**M12 --- Perimeter**

The student calculated the perimeter of a rectangular garden by adding
its length and width once (5 + 3 = 8). This identifies a relevant
operation but does not account for all four sides.

Condition A varied across repeated evaluations, while Condition B
consistently assigned the reference score of 1. This is an example in
which the rubric-based condition produced a more stable classification
aligned with the reference annotation.

### 5.2 Cases that revealed model limitations

**M07 --- Arithmetic inconsistency**

The student correctly described the procedure for calculating
three-fifths of 20: divide 20 by 5 and multiply the result by 3. The
intermediate calculation gives 12, but the student reported 15 euros as
the final answer. The reference score was therefore 2, reflecting an
appropriate strategy accompanied by an incorrect final result.

Gemini assigned a score of 3 in all six evaluations across both
conditions and described the calculation as correct. The model therefore
failed to detect an arithmetic inconsistency explicitly present in the
response. This illustrates that repeated agreement between model runs
does not guarantee accurate evaluation.

**M11 --- Ambiguous classification at the lower end of the scale**

The student interpreted "half" as adding 2 and calculated 12 + 2 = 14.
The reference annotation assigned a score of 1, whereas Gemini
consistently assigned a score of 0 under both conditions.

This disagreement raised a methodological question: does attempting an
incorrect operation involving the number 2 provide sufficient evidence
of very limited mathematical understanding, or does failing to identify
the fundamental operation required by the problem justify a score of 0?
The case is discussed further in the methodological review.

## 6. Methodological Review

### Issue 001 --- Ambiguity in the operational definitions of scores 0 and 1

The disagreement observed in M11 highlighted a lack of precision in the
operational distinction between the two lowest scoring levels.

The reference annotation treated the response as evidence of very
limited understanding because the student attempted an operation
involving the number 2, although the operation was conceptually
incorrect. Gemini assigned a score of 0, apparently treating the failure
to associate half with division as an absence of demonstrated
understanding.

The central issue is not simply which score is preferable for this
individual response. Rather, the current rubric does not specify
sufficiently clear observable criteria for distinguishing between no
demonstrated understanding and very limited understanding in borderline
cases.

A proposed improvement is to define each scoring level through more
detailed response patterns and classification rules. For example, the
rubric could distinguish between responses showing no relevant
mathematical evidence and responses showing a limited but incorrect
attempt to apply a relevant concept or operation.

The reference annotation was not changed. The purpose of this review was
to document the ambiguity and propose a methodological improvement, not
to revise the dataset or rerun the experiment.

## 7. Limitations and Future Improvements

The findings should be interpreted in light of several limitations:

-   **Small dataset:** The experiment included only 15 items, which
    limits the range of mathematical problems and response patterns
    represented.
-   **Synthetic data and reference annotations:** The dataset and
    reference scores were created for demonstration purposes and have
    not been validated against real student work or teacher assessments.
-   **Single model:** Only Gemini 3.5 Flash Lite was evaluated. The
    findings cannot be assumed to apply to other models.
-   **Limited number of repeated evaluations:** Three runs per item and
    condition provide only a narrow indication of run-to-run
    consistency.
-   **Model configuration:** The experiment used a fixed model
    configuration, including a temperature setting of 0.0. Different
    settings may produce different patterns of variability.
-   **Descriptive analysis:** The results are descriptive and do not
    establish statistically significant differences between the two
    prompting conditions.
-   **Reference-score uncertainty:** The analysis assumes the synthetic
    reference annotations are appropriate, although M11 demonstrates
    that scoring criteria can leave room for interpretation.

Future work could expand the dataset, include responses annotated
independently by human evaluators, assess inter-rater agreement, compare
additional models and prompting strategies, and refine the operational
definitions of the scoring rubric. More extensive repeated evaluations
and a carefully designed statistical analysis would also be needed to
examine performance differences more robustly.

## 8. Conclusions

Within the scope of this small exploratory experiment, the rubric-based
prompting condition (B) showed indications of better performance than
the general prompting condition (A). It achieved a lower mean absolute
error, higher exact agreement, a slightly higher quadratic weighted
kappa, and lower observed run-to-run variability.

These results suggest that providing explicit scoring criteria may help
guide an LLM towards more accurate and consistent assessments of
mathematical reasoning. However, the findings do not establish that
rubric-based prompting is generally superior, nor do they demonstrate
that the approach is suitable for real-world educational assessment.

The experiment also highlights the importance of clearly defined scoring
criteria. As illustrated by M11, insufficiently precise operational
definitions can create ambiguous cases and make consistent
classification more difficult.

Finally, M07 demonstrates that even when instructions and scoring
criteria are provided, an LLM may overlook an evident arithmetic
inconsistency and produce an incorrect justification. Greater
consistency does not necessarily mean greater accuracy, and structured
outputs or explicit rubrics do not eliminate the need to critically
inspect model decisions.

Overall, the experiment illustrates the value of evaluating LLM-based
assessment systems not only through aggregate performance metrics, but
also through item-level analysis and qualitative examination of their
errors. A robust evaluation process should consider what the model gets
right, where it fails, and whether the evaluation criteria themselves
are sufficiently clear.
