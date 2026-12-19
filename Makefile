SITE ?= ../www-maxpdotnet
PUBLISH ?= ../system/bin/publish-project
PORT ?= 8000

.PHONY: build site preview deploy-staging deploy-prod deploy-status rollback prune-check prune

build: node_modules/.bin/tsc
	python3 build.py
	$(MAKE) -C mb/slow OUT=../../build/math/mb/slow

node_modules/.bin/tsc: package.json package-lock.json
	npm ci --ignore-scripts --no-fund --no-audit

# Only the maxp.net version needs a sibling checkout.
site: build
	python3 "$(SITE)/scripts/integrate-project.py" build math

preview: site
	@echo "Open http://127.0.0.1:$(PORT)/math/"
	python3 -m http.server --bind 127.0.0.1 --directory build $(PORT)

deploy-staging: site
	"$(PUBLISH)" math staging build/math

deploy-prod:
	"$(PUBLISH)" math promote

deploy-status:
	"$(PUBLISH)" math status

rollback prune-check prune:
	"$(PUBLISH)" math $@
