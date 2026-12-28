/* I3, chapter 12: two chains that grow with the same errors; see figure.yaml. */
chbFigure("grow-a-chain-with-errors", (function () {
  var W = 460, H = 260, GRAY = "#334155", UP = "#1D4ED8", DOWN = "#BE123C", X = 18, STEP = 18.2;
  var CHANCE = [0.7, 0.8, 0.72, 0.15, 0.34, 0.04, 0.4, 0.46, 0.93, 0.82, 0.16, 0.2, 0.15, 0.6, 0.44, 0.22, 0.9, 0.64, 0.07, 0.77, 0.7, 0.54, 0.66, 0.75];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(p, q, hex, wide, dash) { return '<line x1="' + p[0].toFixed(1) + '" y1="' + p[1].toFixed(1) + '" x2="' + q[0].toFixed(1) + '" y2="' + q[1].toFixed(1) + '" stroke-width="' + wide + '" ' + ink("stroke", hex) + (dash ? ' stroke-dasharray="6 5"' : "") + "/>"; }
  function ball(p, r, hex) { return '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="' + r + '" stroke="var(--paper, #fff)" stroke-width="1" ' + ink("fill", hex) + "/>"; }
  function grow(v, last) {
    var up = true, units = [], r = 0, k, bad;
    for (k = 0; k < v.n; k++) {
      bad = CHANCE[k] < v.e / 100;
      units.push({ up: last ? (bad ? !up : up) : !bad, bad: bad });
      up = units[k].up;
      if (k && units[k].up !== units[k - 1].up) r++;
    }
    return { units: units, r: r };
  }
  function chain(units, y) {
    var out = line([X - 9, y], [X + STEP * (units.length - 1) + 9, y], GRAY, 3), k, q, p;
    for (k = 0; k < units.length; k++) {
      q = [X + STEP * k, y]; p = [q[0], units[k].up ? y - 26 : y + 26];
      out += line(q, p, units[k].up ? UP : DOWN, 3) + ball(p, 5, units[k].up ? UP : DOWN);
      if (units[k].bad) out += '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="8.5" fill="none" stroke-width="2" ' + ink("stroke", DOWN) + "/>";
      if (k) out += text(q[0] - STEP / 2, y + 52, units[k].up === units[k - 1].up ? "m" : "r", "middle", units[k].up === units[k - 1].up ? "" : ' font-weight="bold"');
    }
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = grow(v, false), b = grow(v, true), n = a.units.filter(function (u) { return u.bad; }).length;
      return { errors: n, rings: a.r, last: b.r, say: n === 0 ? "none" : a.r === b.r ? "same" : "differ" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += text(10, 20, vi ? "Hai vòng quyết định" : "The rings decide", "start") + chain(grow(v, false).units, 60);
      out += text(10, 148, vi ? "Đơn vị cuối quyết định" : "The last unit decides", "start") + chain(grow(v, true).units, 188);
      return out;
    },
  };
})());
