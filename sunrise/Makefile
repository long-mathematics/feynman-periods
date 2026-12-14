SAGEPY ?= python3
.PHONY: check pdf clean
check:
	$(SAGEPY) check.py > verification.tmp
	diff -u verification.txt verification.tmp
	cat verification.tmp
	$(SAGEPY) -B branches.py > branches.tmp
	diff -u branches.txt branches.tmp
	cat branches.tmp
	$(SAGEPY) -B comparison.py > comparison.tmp
	diff -u comparison.txt comparison.tmp
	cat comparison.tmp

pdf:
	latexmk -pdf -halt-on-error -interaction=nonstopmode sunrise.tex audit.tex comparison-audit.tex

clean:
	latexmk -c sunrise.tex audit.tex comparison-audit.tex
