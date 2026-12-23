/* O1, chapter 6: a molecule with four groups on a pocket with three places. ORDER gives for each hand and each group that points up the
   other three groups with the clock from the top. See figure.yaml. */
chbFigure("two-hands-one-pocket", (function () {
  var W = 360, H = 270, CX = 180, CY = 138, FAR = 72, PLACES = ["COOH", "ring", "CH3"], UP = ["H", "CH3", "ring", "COOH"];
  var INK = { COOH: "#BE123C", ring: "#1D4ED8", CH3: "#15803D", H: "#64748B" };
  var ORDER = {"1": [["COOH", "ring", "CH3"], ["COOH", "H", "ring"], ["COOH", "CH3", "H"], ["ring", "H", "CH3"]], "2": [["COOH", "CH3", "ring"], ["COOH", "ring", "H"], ["COOH", "H", "CH3"], ["ring", "CH3", "H"]]};
  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function on(v) {
    var a = ORDER[v.hand][v.up - 1];
    return PLACES.map(function (p, k) { return a[(k - v.turn + 3) % 3]; });
  }
  function spot(k) { var a = (90 - 120 * k) * Math.PI / 180; return [CX + FAR * Math.cos(a), CY - FAR * Math.sin(a)]; }
  function shape(p, g, r, style) {
    if (g === "COOH" || g === "H") return '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="' + (g === "H" ? 0.72 * r : r).toFixed(1) + '" style="' + style + '"/>';
    var n = g === "ring" ? 6 : 4, a0 = n === 6 ? 90 : 45, R = r * (n === 6 ? 1.08 : 1.18), pts = [], k, a;
    for (k = 0; k < n; k++) { a = (a0 + 360 * k / n) * Math.PI / 180; pts.push((p[0] + R * Math.cos(a)).toFixed(1) + "," + (p[1] - R * Math.sin(a)).toFixed(1)); }
    return '<polygon points="' + pts.join(" ") + '" style="' + style + '"/>';
  }
  function name(p, g, t) {
    var word = g === "CH3" ? 'CH<tspan font-size="70%" dy="3">3</tspan>' : g === "ring" && t.lang === "vi" ? "vòng" : g;
    return '<text class="lab" x="' + p[0].toFixed(1) + '" y="' + (p[1] + 4.5).toFixed(1) + '" text-anchor="middle">' + word + "</text>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = on(v).filter(function (g, k) { return g === PLACES[k]; }).length;
      return { right: n, say: n === 3 ? "all" : n === 2 ? "two" : "few" };
    },
    draw: function (v, m, t) {
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', mid = [CX, CY];
      out += '<circle cx="' + CX + '" cy="' + CY + '" r="124" stroke-width="1" style="' + ink("fill", "#A78B6A", 28) + ";" + ink("stroke", "#A78B6A") + '"/>';
      PLACES.forEach(function (g, k) { out += shape(spot(k), g, 39, "stroke-width:2.2;" + ink("stroke", INK[g]) + ";fill:var(--paper, #ffffff)"); });
      on(v).forEach(function (g, k) { var p = spot(k); out += '<line class="line" x1="' + CX + '" y1="' + CY + '" x2="' + p[0].toFixed(1) + '" y2="' + p[1].toFixed(1) + '" style="stroke-width:3"/>'; });
      on(v).forEach(function (g, k) { out += shape(spot(k), g, 27, "stroke-width:1.4;" + ink("fill", INK[g], 35) + ";" + ink("stroke", INK[g])) + name(spot(k), g, t); });
      var top = UP[v.up - 1];
      out += shape(mid, top, 23, "stroke-width:2;" + ink("stroke", INK[top]) + ";fill:var(--paper, #ffffff)") + name(mid, top, t);
      return out + '<text class="lab" x="16" y="24" text-anchor="start">(<tspan class="it">' + (v.hand === 1 ? "S" : "R") + "</tspan>)</text>";
    },
  };
})());
