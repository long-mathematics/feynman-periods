SAGEPY ?= python3
.PHONY: check pdf clean
check:
	$(SAGEPY) check.py > verification.tmp
	diff -u verification.txt verification.tmp
	cat verification.tmp
	$(SAGEPY) -B branches.py > branches.tmp
	diff -u branches.txt branches.tmp
	cat branches.tmp

pdf:
	latexmk -pdf -halt-on-error -interaction=nonstopmode sunrise.tex audit.tex

clean:
	latexmk -c sunrise.tex audit.tex
