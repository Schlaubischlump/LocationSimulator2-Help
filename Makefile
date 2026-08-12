OUTPUT_ROOT ?= ../LocationSimulator2/App/Resources

.PHONY: all test validate

all:
	python3 generate_universal_help.py --output-root "$(OUTPUT_ROOT)"

validate:
	python3 generate_universal_help.py --output-root "$(OUTPUT_ROOT)" --validate-only

test:
	python3 -m unittest discover -s tests
