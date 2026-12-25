CFLAGS = -std=c11 -Wall -Wextra -Werror -pedantic -O2
export PYTHONDONTWRITEBYTECODE=1
.PHONY: test clean
replay exhaustive: %: %.c encoder.c encoder.h
	$(CC) $(CFLAGS) encoder.c $< -o $@
test: replay exhaustive
	./exhaustive
	python3 -m unittest -v test_replay
	python3 scene.py | diff - capture.txt
clean:
	rm -f replay exhaustive
