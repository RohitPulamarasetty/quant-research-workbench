.PHONY: test example
test:
	python -m unittest discover -s tests -v
example:
	python -m quant_research_hub
