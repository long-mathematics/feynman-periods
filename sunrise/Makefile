SAGEPY ?= python3
.PHONY: check pdf clean
check:
	$(SAGEPY) check.py > verification.tmp
	diff -u verification.txt verification.tmp
	cat verification.tmp
	$(SAGEPY) -B branches.py > branches.tmp
	diff -u branches.txt branches.tmp
	cat branches.tmp
	$(SAGEPY) -B jets.py > jets.tmp
	diff -u jets.txt jets.tmp
	cat jets.tmp
	$(SAGEPY) -B comparison.py > comparison.tmp
	diff -u comparison.txt comparison.tmp
	cat comparison.tmp
	$(SAGEPY) -B availability.py > availability.tmp
	diff -u availability.txt availability.tmp
	cat availability.tmp
	$(SAGEPY) -B adelic.py > adelic.tmp
	diff -u adelic.txt adelic.tmp
	cat adelic.tmp

pdf:
	latexmk -pdf -halt-on-error -interaction=nonstopmode sunrise.tex audit.tex comparison-audit.tex availability-audit.tex adelic-audit.tex

clean:
	latexmk -c sunrise.tex audit.tex comparison-audit.tex availability-audit.tex adelic-audit.tex
