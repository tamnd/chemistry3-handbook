/* P9, chapter 3: up, cooling, down, cooling. Two equal valleys, and you choose how far one is pushed to the side; see figure.yaml. */
chbFigure("up-high-down-low", (function () {
  var W = 460, H = 330, VIOLET = "#6D28D9", BLUE = "#1D4ED8", ORANGE = "#B45309", GREY = "#6B7280";
  var LOW = 296, HIGH = 146, A = 140, RUNG = 14; // the floors of the two valleys, the middle of the lower one, one step of shaking
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor, color) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (color ? ' style="fill:' + ink(color) + '"' : "") + ">" + s + "</text>"; }
  function big(n) { return String(n).replace(/(\d)(\d{3})$/, "$1,$2"); }
  function arrow(x, y0, y1, color, on) {
    var d = y1 > y0 ? -8 : 8, o = on ? 1 : 0.18;
    return '<path d="M' + x.toFixed(1) + " " + y0.toFixed(1) + "V" + (y1 + d).toFixed(1) + '" style="fill:none;stroke:' + ink(color) + ';stroke-width:3;opacity:' + o + '"/><path d="M' + (x - 6).toFixed(1) + " " + (y1 + d).toFixed(1) + "h12L" + x.toFixed(1) + " " + y1.toFixed(1) + 'z" style="fill:' + ink(color) + ";opacity:" + o + '"/>';
  }
  function wavy(x0, y0, x1, y1, on) {
    var n = 60, d = "", l = Math.sqrt((x1 - x0) * (x1 - x0) + (y1 - y0) * (y1 - y0)), i, s, u;
    if (l < 12) return "";
    for (i = 0; i <= n; i++) { s = i / n; u = 3.5 * Math.sin(2 * Math.PI * s * Math.max(2, Math.round(l / 16))) * (i === n ? 0 : 1); d += (i ? "L" : "M") + (x0 + (x1 - x0) * s - (y1 - y0) / l * u).toFixed(1) + " " + (y0 + (y1 - y0) * s + (x1 - x0) / l * u).toFixed(1); }
    return '<path d="' + d + '" style="fill:none;stroke:' + ink(GREY) + ";stroke-width:2;opacity:" + (on ? 1 : 0.18) + '"/>';
  }
  function valley(x, y, color, name) {
    var d = "", k, s = "", i, w;
    for (i = -40; i <= 40; i++) d += (i === -40 ? "M" : "L") + (x + 2.5 * i).toFixed(1) + " " + (y + 5 - 0.0103 * 6.25 * i * i).toFixed(1);
    for (k = 0; k < 6; k++) { w = Math.sqrt((5 + RUNG * k) / 0.0103); s += '<line x1="' + (x - w).toFixed(1) + '" x2="' + (x + w).toFixed(1) + '" y1="' + (y - RUNG * k) + '" y2="' + (y - RUNG * k) + '" style="stroke:' + ink(color) + ';stroke-width:0.8"/>'; }
    return s + '<path d="' + d + '" style="fill:none;stroke:' + ink(color) + ';stroke-width:2.2"/>' + text("lab", x - 108, y - 92, name, "end", color);
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var cool = 1200 * v.push;
      return { up: 20000 + cool, down: 20000 - cool, shift: 2 * cool, say: v.push === 0 ? "equal" : ["", "one", "two", "three", "four"][Math.round(v.step)] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = Math.round(v.step), c = RUNG * v.push, b = A + Math.sqrt(c / 0.0103), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += valley(A, LOW, "#1F2328", "S₀") + valley(b, HIGH, ORANGE, "S₁");
      out += arrow(A, LOW, HIGH - c, VIOLET, n >= 1) + wavy(A + 5, HIGH - c + 2, b - 6, HIGH - 3, n >= 2) + arrow(b, HIGH, LOW - c, BLUE, n >= 3) + wavy(b - 5, LOW - c + 2, A + 8, LOW - 3, n >= 4);
      var at = [[A, HIGH - c], [b, HIGH], [b, LOW - c], [A, LOW]][n - 1];
      out += '<circle cx="' + t.f2(at[0]) + '" cy="' + t.f2(at[1]) + '" r="6" style="fill:' + ink(ORANGE) + '"/>';
      var x = 385, y = 300, k = 200 / 27200, parts = [[m.down, BLUE, vi ? "photon ra" : "photon out"], [m.shift / 2, GREY, vi ? "nguội lần 2" : "2nd cooling"], [m.shift / 2, GREY, vi ? "nguội lần 1" : "1st cooling"]];
      parts.forEach(function (p) {
        var h = p[0] * k;
        if (h > 0) out += '<rect x="' + x + '" y="' + t.f2(y - h) + '" width="26" height="' + t.f2(h) + '" style="fill:' + ink(p[1]) + ";fill-opacity:0.3;stroke:" + ink(p[1]) + '"/>';
        if (h > 9) out += text("num", x - 5, y - h / 2 + 4, p[2], "end", p[1]);
        y -= h;
      });
      return out + text("lab", x + 13, y - 10, vi ? "photon vào" : "photon in", "middle", VIOLET);
    }
  };
})());
