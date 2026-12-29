
from deepeval.metrics import GEval
from deepeval.test_case import SingleTurnParams

from evaluation.evaluator_config import evaluator


correctness_metric = GEval(
    name="Test Case Correctness",

    criteria="""
    Evaluate whether the generated test cases correctly and
    completely follow the given requirement.

    Check:

    1. Requirement Alignment:
       The test scenario must accurately reflect the requirement.

    2. Test Steps:
       Steps must be logical, complete, and sufficient to verify
       the required behavior.

    3. Verification:
       Test steps must include an explicit way to verify the
       application's response or behavior.

    4. Expected Result:
       Expected results must describe the correct and observable
       application behavior.

    5. Completeness:
       Missing essential verification steps or expected-result
       details must be treated as significant weaknesses.

    6. Incorrect Behavior:
       Contradictions with the requirement must receive a very
       low evaluation score.
    """,

    evaluation_params=[
        SingleTurnParams.INPUT,
        SingleTurnParams.ACTUAL_OUTPUT,
        
    ],

    model=evaluator,
    threshold=0.7
)
