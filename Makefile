# MDST Pipeline — convenience commands
# Usage: make <target> [CSV=path/to/products.csv] [IMAGE=path/to/img.jpg] ...

.PHONY: help install batch batch-force single merge status retry retry-paused clean run

CSV      ?= products.csv
IMAGE    ?=
TITLE    ?=
DESC     ?=
URL      ?=
ID       ?= single_product
OUT_DIR  ?= ./output
MASTER   ?= ./output/master_catalog.csv

help:
	@echo ""
	@echo "MDST Pipeline Commands"
	@echo "────────────────────────────────────────────────────"
	@echo "  make install              Install Python dependencies"
	@echo ""
	@echo "  make batch CSV=products.csv"
	@echo "                            Process all products in a CSV"
	@echo ""
	@echo "  make batch-force CSV=products.csv"
	@echo "                            Reprocess all products (ignores checkpoint)"
	@echo ""
	@echo "  make single IMAGE=img.jpg TITLE='Black Abaya' DESC='...' ID=P001"
	@echo "                            Process one product"
	@echo ""
	@echo "  make merge                Merge subcategory CSVs → master_catalog.csv"
	@echo ""
	@echo "  make status               Show checkpoint progress"
	@echo ""
	@echo "  make retry CSV=products.csv"
	@echo "                            Retry only incomplete products (skips paused)"
	@echo ""
	@echo "  make retry-paused CSV=products.csv"
	@echo "                            Also retry paused (other-category) products"
	@echo ""
	@echo "  make clean                Delete output CSVs and checkpoint"
	@echo ""
	@echo "  make run CSV=products.csv"
	@echo "                            batch → merge in one step"
	@echo ""

install:
	pip install -r requirements.txt

batch:
	python pipeline.py --output-dir $(OUT_DIR) batch --csv $(CSV)

batch-force:
	python pipeline.py --output-dir $(OUT_DIR) batch --csv $(CSV) --force

single:
	python pipeline.py --output-dir $(OUT_DIR) single \
		--image "$(IMAGE)" \
		--title "$(TITLE)" \
		--description "$(DESC)" \
		--url "$(URL)" \
		--product-id "$(ID)"

merge:
	python pipeline.py merge --input-dir $(OUT_DIR) --output $(MASTER)

status:
	python pipeline.py status

retry:
	python pipeline.py --output-dir $(OUT_DIR) retry --csv $(CSV)

retry-paused:
	python pipeline.py --output-dir $(OUT_DIR) retry --csv $(CSV) --force

clean:
	rm -f $(OUT_DIR)/*.csv $(OUT_DIR)/.checkpoint.json
	@echo "Output directory cleaned."

# Shortcut: full run + merge
run: batch merge
