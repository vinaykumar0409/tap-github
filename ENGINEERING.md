# Resolve dependent repository pagination against the response URL

I fixed initial package selection and subsequent pagination in the dependents stream. The regression uses two recorded-shape HTML pages with mocked HTTP, exercises repositories with and without a package menu, and checks both the URLs requested and the records emitted.

Upstream: https://github.com/MeltanoLabs/tap-github

Regression coverage: [tests/test_dependents_pagination.py](tests/test_dependents_pagination.py)
Base revision: 525d29e8ca96c106c18c8da9ae65a86a7e2efeec
