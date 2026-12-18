.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1666 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1666 demo
grafico:
	./bin/ara1666 grafico assets/grafico.svg
serve:
	./bin/ara1666 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1666 grafico assets/.grafico-check.svg
	diff assets/grafico.svg assets/.grafico-check.svg
	rm -f assets/.grafico-check.svg
	./bin/ara1666 demo > /dev/null
	./bin/ara1666 analyze exemplo/input.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
	rm -f assets/.grafico-check.svg
