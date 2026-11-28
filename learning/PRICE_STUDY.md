# Lab 1 · When a positive average hides a loss

**Question.** Can three sessions have a positive arithmetic mean return and still leave the holder poorer?

Before running the program, write down the wealth of an investor holding one unit at each synthetic close: 100, 110, 88, 99. There are four valuations and three returns. Divide each close by its predecessor and subtract one.

    python -m quant_research_hub --periods 1

The return vector is 0.10, −0.20, 0.125. Its mean is positive. Compounding gives 1.10 × 0.80 × 1.125 = 0.99, a 1% loss. The largest fall from a preceding peak is 88/110 − 1 = −20%. The last close still sits 10% below that peak.

Change the annualization parameter to 252. Sample standard deviation uses two degrees of freedom. Volatility scales by √252, while cumulative return and drawdown stay fixed. Explain why estimating a year's risk from three observations is unstable.

Copy the fixture to a temporary directory and remove the Monday close. Pass the modified file with the original calendar using the CLI flags in the README. The adapter should reject the missing session. Explain what forward filling would do to the Monday return and the next return.

**Submission.** Provide the two input hashes, the arithmetic and compounded outcomes, and one sentence each on missing observations, calendar choice and the limits of the annualization assumption.
