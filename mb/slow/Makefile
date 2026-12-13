OUT ?= .
TSC = ../../node_modules/.bin/tsc
TARGETS = $(OUT)/slow.js $(OUT)/renderworker.js

.PHONY: all clean
all: $(TARGETS)

$(TSC):
	$(MAKE) -C ../.. node_modules/.bin/tsc

# The page and worker are separate programs with separate globals.
$(OUT)/%.js: %.ts $(TSC)
	$(TSC) --target es2016 --noEmitOnError --outDir "$(OUT)" "$<"

clean:
	rm -f $(TARGETS) *~
