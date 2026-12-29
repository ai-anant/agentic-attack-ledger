(function () {
  var root = document.querySelector("[data-ledger]");
  if (!root) return;
  var table = document.querySelector("table.ledger");
  if (!table) return;

  var rows = Array.prototype.slice.call(table.querySelectorAll("tbody tr"));
  var chips = Array.prototype.slice.call(root.querySelectorAll(".chip[data-facet]"));
  var resets = Array.prototype.slice.call(document.querySelectorAll("[data-reset]"));
  var search = document.getElementById("ledger-search");
  var shown = root.querySelector("[data-shown]");
  var empty = document.querySelector("[data-empty]");
  var facets = ["vector", "cve_age", "framework"];
  var state = { vector: [], cve_age: [], framework: [], q: "" };

  function tokens(row) {
    return (row.getAttribute("data-frameworks") || "").split(/\s+/).filter(Boolean);
  }

  function attrName(facet) {
    return "data-" + facet.replace("_", "");
  }

  function has(row, facet) {
    var picked = state[facet];
    if (!picked.length) return true;
    if (facet === "framework") {
      var t = tokens(row);
      return picked.some(function (v) { return t.indexOf(v) !== -1; });
    }
    var val = row.getAttribute(attrName(facet));
    return picked.indexOf(val) !== -1;
  }

  function matches(row, skip) {
    if (state.q && (row.getAttribute("data-search") || "").indexOf(state.q) === -1) return false;
    for (var i = 0; i < facets.length; i++) {
      var f = facets[i];
      if (f !== skip && !has(row, f)) return false;
    }
    return true;
  }

  function apply() {
    var n = 0;
    rows.forEach(function (row) {
      var ok = matches(row);
      row.hidden = !ok;
      if (ok) n += 1;
    });
    if (shown) shown.textContent = String(n);
    if (empty) empty.hidden = n !== 0;

    chips.forEach(function (chip) {
      var facet = chip.getAttribute("data-facet");
      var value = chip.getAttribute("data-value");
      var count = 0;
      rows.forEach(function (row) {
        if (!matches(row, facet)) return;
        var hit = false;
        if (facet === "framework") hit = tokens(row).indexOf(value) !== -1;
        else hit = row.getAttribute(attrName(facet)) === value;
        if (hit) count += 1;
      });
      var badge = chip.querySelector(".chip-n");
      if (badge) badge.textContent = String(count);
      chip.setAttribute("aria-pressed", state[facet].indexOf(value) !== -1 ? "true" : "false");
    });

    var active = state.vector.length + state.cve_age.length + state.framework.length > 0 || state.q !== "";
    resets.forEach(function (b) { b.hidden = !active; });
  }

  chips.forEach(function (chip) {
    chip.addEventListener("click", function () {
      var facet = chip.getAttribute("data-facet");
      var value = chip.getAttribute("data-value");
      var arr = state[facet];
      var i = arr.indexOf(value);
      if (i === -1) arr.push(value);
      else arr.splice(i, 1);
      apply();
    });
  });

  resets.forEach(function (button) {
    button.addEventListener("click", function () {
      state.vector = [];
      state.cve_age = [];
      state.framework = [];
      state.q = "";
      if (search) search.value = "";
      apply();
    });
  });

  if (search) {
    search.addEventListener("input", function () {
      state.q = search.value.trim().toLowerCase();
      apply();
    });
  }

  apply();
})();
