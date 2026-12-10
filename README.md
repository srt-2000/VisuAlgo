# VisuAlgo

Streamlit app for learning algorithms through interactive demos and step-by-step result tables.

## Features

- **About** — short intro and links.
- **Binary search** — pick a sorted integer range and a target; see each midpoint check in a table.
- **Insertion sort** — generate a random list, sort it, and inspect every insertion step.
- **Bubble sort** — generate a random list, sort it, and inspect every adjacent comparison.
- **Selection sort** — generate a random list, sort it, and inspect every minimum swap into place.
- **Quick sort** — generate a random list; inspect each partition (pivot, left/middle/right) and recursion depth/side.
- **Merge sort** — generate a random list; inspect each merge of sorted halves and recursion depth/side.

Sidebar groups pages into **Searching** and **Sorting** (plus About at the top).

## Tech stack

<table>
  <thead>
    <tr>
      <th>Tool</th>
      <th>Role</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Python 3.12+</td>
      <td>Runtime (<code>requires-python = "&gt;=3.12"</code>)</td>
    </tr>
    <tr>
      <td><a href="https://streamlit.io/">Streamlit</a> 1.65.0</td>
      <td>UI and navigation</td>
    </tr>
    <tr>
      <td>Pandas 3.0.6</td>
      <td>Step logs rendered as tables</td>
    </tr>
    <tr>
      <td>pandas-stubs 3.0.5.260914</td>
      <td>Dev group: typing stubs for pandas</td>
    </tr>
    <tr>
      <td>loguru 0.7.3</td>
      <td>Service-layer warnings</td>
    </tr>
    <tr>
      <td>Pytest 9.1.1</td>
      <td>Dev group: unit tests</td>
    </tr>
    <tr>
      <td>Ruff 0.17.0</td>
      <td>Dev group: format and lint (line length 120, double quotes)</td>
    </tr>
    <tr>
      <td>mypy 2.4.0</td>
      <td>Dev group: static typing (<code>strict = true</code>; tests relax <code>disallow_untyped_defs</code>)</td>
    </tr>
    <tr>
      <td><a href="https://docs.astral.sh/uv/">uv</a></td>
      <td>Lockfile and dependency sync (<code>uv sync</code> installs the <code>dev</code> group)</td>
    </tr>
  </tbody>
</table>

## Layout

Application code lives under `backend/` and `frontend/`. Tests mirror those layers.
Simple sorts (insertion / bubble / selection) share `BaseSortStepValueObject` /
`BaseSortAlgorithmLogDTO`. Divide-and-conquer sorts (quick / merge) share
`BaseRecursionSortStepValueObject` / `BaseRecursionSortAlgorithmLogDTO` plus
algorithm-specific step and log types in `backend/domains/sorting.py`.

```text
VisuAlgo/
├── backend/
│   ├── algorithms/
│   │   ├── binary_search.py           # BinarySearch.iter_steps
│   │   └── sorting/
│   │       ├── constants.py           # RecursionTreeSide (root / left / right)
│   │       ├── bubble.py              # BubbleSorter.iter_steps
│   │       ├── insertion.py           # InsertionSorter.iter_steps
│   │       ├── selection.py           # SelectionSorter.iter_steps
│   │       ├── quick.py               # QuickSorter.iter_steps
│   │       └── merge.py               # MergeSorter.iter_steps
│   ├── domains/
│   │   ├── base.py                    # BaseAlgorithmLogDTO; simple + recursion sort bases
│   │   ├── binary_search.py           # step VO + BinarySearchAlgorithmLogDTO
│   │   ├── sorting.py                 # Quick/Merge step VOs + log DTOs
│   │   └── constants.py               # BinarySearchStatus, SortingStatus
│   ├── services/
│   │   ├── binary_search.py           # BinarySearchProcessDataLogger
│   │   ├── sorting/
│   │   │   ├── bubble.py              # BubbleSortProcessDataLogger
│   │   │   ├── insertion.py           # InsertionSortProcessDataLogger
│   │   │   ├── selection.py           # SelectionSortProcessDataLogger
│   │   │   ├── quick.py               # QuickSortProcessDataLogger
│   │   │   └── merge.py               # MergeSortProcessDataLogger
│   │   ├── constants.py               # log column labels and messages
│   │   └── exceptions.py
│   └── utils/
│       ├── common.py                  # unpack_sublists_to_array (quick-sort buckets)
│       ├── dataframe.py               # log DTO → pandas DataFrame
│       ├── elements.py                # slider midpoint helper
│       ├── sorting.py                 # random list + two sort-status helpers
│       └── constants.py               # DataFrame row-label literals
├── frontend/
│   ├── domains/
│   │   └── session.py                 # SortingPageStateDomain (list + log in session)
│   ├── session/
│   │   ├── constants.py               # PageName keys per sorting page
│   │   └── sorting/
│   │       └── session_state.py       # get_sorting_page_state
│   ├── navigation/
│   │   ├── pages_containers.py        # About / Searching / Sorting page registries
│   │   ├── navigation_fabric.py       # sidebar section map for st.navigation
│   │   └── element_settings.py        # nav titles; page paths from secrets
│   ├── pages/
│   │   ├── about/                     # page_about.py, content, element_settings
│   │   ├── binary_search/             # page, content, element_settings
│   │   └── sorting/
│   │       ├── constants.py           # shared captions
│   │       ├── element_settings.py    # shared widgets for sort pages
│   │       ├── bubble/                # page, content
│   │       ├── insertion/             # page, content
│   │       ├── selection/             # page, content
│   │       ├── quick/                 # page, content
│   │       └── merge/                 # page, content
│   └── element_settings.py            # shared titles, icons, table/slider literals
├── tests/
│   ├── backend/
│   │   ├── algorithms/
│   │   │   ├── binary_search/         # iter_steps invariants + golden cases
│   │   │   └── sorting/
│   │   │       ├── bubble_sort/
│   │   │       ├── insertion_sort/
│   │   │       ├── selection_sort/
│   │   │       ├── quick/
│   │   │       └── merge/
│   │   ├── domains/                   # BaseAlgorithmLogDTO.clear
│   │   ├── services/
│   │   │   ├── binary_search/         # ProcessDataLogger recording and errors
│   │   │   └── sorting/               # bubble / insertion / selection / quick / merge
│   │   └── utils/                     # sorting helpers, dataframe builder, unpack
│   └── frontend/
│       ├── navigation/                # page containers and sidebar map
│       └── session/
│           └── sorting/               # get_sorting_page_state
├── .streamlit_example/
│   └── example_secrets.toml           # template for local page paths
├── main.py                            # st.navigation entrypoint
├── Dockerfile                         # server image; expects .streamlit/secrets.toml
├── .dockerignore
├── makefile
├── pyproject.toml
└── uv.lock
```

## How it fits together

```text
Streamlit page
    → get_sorting_page_state(PageName.*)   # sorting pages only
    → *ProcessDataLogger.get_result_and_process_data(...)
        → Algorithm.iter_steps(...)  yields frozen step value objects
        → append each step into a BaseAlgorithmLogDTO subclass (parallel lists)
    → get_dataframe_for_result_table(log) → st.table
```

<table>
  <thead>
    <tr>
      <th>Layer</th>
      <th>Responsibility</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>backend/domains</code></td>
      <td>Immutable step snapshots; column-oriented run logs; status enums</td>
    </tr>
    <tr>
      <td><code>backend/algorithms</code></td>
      <td>Pure logic; generators only (no UI, no pandas)</td>
    </tr>
    <tr>
      <td><code>backend/services</code></td>
      <td>Run an algorithm, fill a log DTO, read last step / raise domain errors</td>
    </tr>
    <tr>
      <td><code>backend/utils</code></td>
      <td>Shared helpers for algorithms, pages, and tests (pandas only in <code>dataframe.py</code>)</td>
    </tr>
    <tr>
      <td><code>frontend/session</code> + <code>frontend/domains</code></td>
      <td>Per-page Streamlit session state for sorting demos</td>
    </tr>
    <tr>
      <td><code>frontend</code></td>
      <td>Widgets, copy, tables, navigation</td>
    </tr>
  </tbody>
</table>

Simple sorts reuse `BaseSortStepValueObject` / `BaseSortAlgorithmLogDTO` from
`backend/domains/base.py`. Quick and merge subclass
`BaseRecursionSortStepValueObject` / `BaseRecursionSortAlgorithmLogDTO` with their
own step VOs and log DTOs in `backend/domains/sorting.py`.
Each sorter still has its own `iter_steps` engine and `*ProcessDataLogger`.

To add another demo, follow the same path: domain types and log DTO → `iter_steps`
implementation → `*ProcessDataLogger` → page package under `frontend/pages/` →
register a `StreamlitPage` in the matching container under
`frontend/navigation/pages_containers.py` → add the script path to Streamlit
secrets → tests under `tests/backend/` (algorithms, services, domains, utils)
and `tests/frontend/` when navigation or session state changes.
For a new sorting page, also add a `PageName` key and use `get_sorting_page_state`.

## Getting started

### With uv (recommended)

```bash
uv sync
# or: make init
```

### Without uv

```bash
python -m venv .venv
source .venv/bin/activate
pip install "streamlit==1.65.0" "loguru>=0.7.3" "pandas>=3.0.6" "pytest>=9.1.1" "ruff==0.17.0" "mypy==2.4.0" "pandas-stubs>=3.0.5.260914"
```

### Streamlit secrets

Navigation loads page file paths from `st.secrets.project_pages_paths` (see `frontend/navigation/element_settings.py`).

1. Copy `.streamlit_example/` to `.streamlit/`.
2. Copy `example_secrets.toml` to `secrets.toml`.
3. Keep paths pointed at `frontend/pages/...` (as in the example).

Do not commit real secrets; `.streamlit/secrets.toml` should stay local.

## Makefile

<table>
  <thead>
    <tr>
      <th>Target</th>
      <th>Command</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>make init</code></td>
      <td><code>uv sync</code></td>
    </tr>
    <tr>
      <td><code>make lock</code></td>
      <td><code>uv lock</code></td>
    </tr>
    <tr>
      <td><code>make test</code></td>
      <td><code>uv run pytest -v</code></td>
    </tr>
    <tr>
      <td><code>make dev</code></td>
      <td><code>uv run streamlit run main.py</code></td>
    </tr>
    <tr>
      <td><code>make format</code></td>
      <td><code>uv run ruff format</code></td>
    </tr>
    <tr>
      <td><code>make lint</code></td>
      <td><code>uv run ruff check --fix</code></td>
    </tr>
  </tbody>
</table>

## Run the app

```bash
make dev
# or: uv run streamlit run main.py
```

## Docker

Prepare Streamlit secrets in the build context (the directory is gitignored):

```bash
cp -a .streamlit_example .streamlit
mv .streamlit/example_secrets.toml .streamlit/secrets.toml
```

Keep `project_pages_paths` pointed at `frontend/pages/...`. Then build and run (container listens on `8501`):

```bash
docker build -t visualgo .
docker run --rm -p 8501:8501 visualgo
```

Open `http://<server>:8501`. To pick up a secrets change without rebuilding, mount the directory over the copy baked into the image:

```bash
docker run --rm -p 8501:8501 -v "$PWD/.streamlit:/app/.streamlit:ro" visualgo
```

## Tests

```bash
make test
# or: uv run pytest -v
# one layer: uv run pytest -v tests/backend
# or: uv run pytest -v tests/frontend
```

Type-check application code (optional):

```bash
uv run mypy backend frontend main.py
```
