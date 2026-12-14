SAGEPY ?= python3
.PHONY: check pdf clean
check:
	$(SAGEPY) check.py > verification.tmp
	diff -u verification.txt verification.tmp
	cat verification.tmp

pdf:
	latexmk -pdf -halt-on-error -interaction=nonstopmode sunrise.tex

clean:
	latexmk -c sunrise.tex
	rm -f verification.tmp
