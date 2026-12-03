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
	cmake -S cjson-ccpp-golden -B cmake-out/cjson-upstream -DENABLE_CJSON_TEST=ON -DCMAKE_BUILD_TYPE=Release
	cmake --build cmake-out/cjson-upstream --config Release
	ctest --test-dir cmake-out/cjson-upstream --output-on-failure

clean:
	rm -rf cmake-out