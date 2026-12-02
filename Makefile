PYTHON ?= python3
DAY ?=

.PHONY: help day setup run

help:
	@echo "make day DAY=1     Create the starter solution and input file for one day (1-12)"
	@echo "make setup         Create starter files for all 12 days"
	@echo "make run DAY=1     Run both parts of one day"

day:
	@test -n "$(DAY)" || (echo "DAY is required, e.g. make day DAY=1"; exit 1)
	@$(PYTHON) utils/new_day.py "$(DAY)"

setup:
	@for day in 1 2 3 4 5 6 7 8 9 10 11 12; do $(PYTHON) utils/new_day.py $$day; done

run:
	@test -n "$(DAY)" || (echo "DAY is required, e.g. make run DAY=1"; exit 1)
	@$(PYTHON) -m "solns.Day_$(DAY)"
