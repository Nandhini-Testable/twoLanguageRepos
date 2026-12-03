.PHONY: native test test-integration test-python test-cjson-upstream clean

native:
	./scripts/build_native.sh

test: native
	python -m pytest

test-integration: native
	python -m pytest integration/tests python-corpus/tests/test_cjson_native_integration.py

test-python:
	cd python-corpus && python -m pytest

test-cjson-upstream:
	cmake -S cjson-ccpp-golden -B build/cjson-upstream -DENABLE_CJSON_TEST=ON -DCMAKE_BUILD_TYPE=Release
	cmake --build build/cjson-upstream --config Release
	ctest --test-dir build/cjson-upstream --output-on-failure

clean:
	rm -rf build build/cjson-upstream