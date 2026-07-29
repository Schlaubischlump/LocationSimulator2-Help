OUTPUT ?= ../../LocationSimulator/Resources/Help.help

.PHONY: all clean

all:
	python3 generate_universal_help.py --output "$(OUTPUT)"

clean:
	rm -rf "$(OUTPUT)"
