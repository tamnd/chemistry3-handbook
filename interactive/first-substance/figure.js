/* P10, chapter 9: the shares of the mark in three substances of a chain, and the substance that looks first at one time; see figure.yaml. */
chbFigure("first-substance", (function () {
  var W = 480, H = 300, A = 12, B = 30, X0 = 46, X1 = 346, Y0 = 250, Y1 = 40, END = 60, HEX = ["#1D4ED8", "#B45309", "#0F766E"];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, hex, bold) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + side + '" style="' + (hex ? ink("fill", hex) : "") + (bold ? ";font-weight:700" : "") + '">' + s + "</text>"; }
  function line(x, y, u, w) { return '<path d="M' + x.toFixed(1) + " " + y.toFixed(1) + " L" + u.toFixed(1) + " " + w.toFixed(1) + '" style="fill:none;stroke-width:1;stroke:var(--ink, #1a1a1a)"/>'; }
  function shares(t) {
    if (t === 0) return [100, 0, 0];
    var p = A * (1 - Math.exp(-t / A)) / t, q = (B - (B * B * Math.exp(-t / B) - A * B * Math.exp(-t / A)) / (B - A)) / t;
    return [100 * p, 100 * q, 100 * (1 - p - q)];
  }
  function px(t) { return X0 + (X1 - X0) * t / END; }
  function py(s) { return Y0 - (Y0 - Y1) * s / 100; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = shares(v.time), top = Math.max(s[0], s[1], s[2]);
      return { first: s[0], second: s[1], third: s[2], say: top === s[0] ? "first" : top === s[1] ? "second" : "third" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", now = [m.first, m.second, m.third], names = vi ? ["thứ nhất", "thứ hai", "thứ ba"] : ["first", "second", "third"], out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, j, d, x;
      out += line(X0, Y0, X1, Y0) + line(X0, Y0, X0, Y1);
      for (k = 0; k <= 60; k += 20) out += line(px(k), Y0, px(k), Y0 + 4) + word(px(k), Y0 + 18, t.num(k, 0), "middle");
      for (k = 0; k <= 100; k += 50) out += line(X0 - 4, py(k), X0, py(k)) + word(X0 - 8, py(k) + 4, t.num(k, 0), "end");
      out += word((X0 + X1) / 2, Y0 + 38, vi ? "thời gian, s" : "time, s", "middle") + word(X0 - 30, Y1 - 16, vi ? "phần của toàn bộ dấu, %" : "share of the whole mark, %", "start");
      for (k = 0; k < 3; k++) {
        d = [];
        for (j = 0; j <= 120; j++) d.push(px(j / 2).toFixed(1) + " " + py(shares(j / 2)[k]).toFixed(1));
        out += '<path d="M' + d.join(" L") + '" style="fill:none;stroke-width:2;' + ink("stroke", HEX[k]) + '"/>';
      }
      out += '<path d="M' + px(v.time).toFixed(1) + " " + Y0 + " V" + Y1 + '" style="fill:none;stroke-width:1.2;stroke-dasharray:4 3;stroke:var(--ink, #1a1a1a)"/>';
      for (k = 0; k < 3; k++) {
        x = 372 + 34 * k;
        out += '<circle cx="' + px(v.time).toFixed(1) + '" cy="' + py(now[k]).toFixed(1) + '" r="4.5" style="' + ink("fill", HEX[k]) + '"/>';
        out += '<rect x="' + x + '" y="' + py(now[k]).toFixed(1) + '" width="24" height="' + (Y0 - py(now[k])).toFixed(1) + '" style="fill-opacity:0.6;' + ink("fill", HEX[k]) + '"/>' + word(x + 12, py(now[k]) - 6, t.num(now[k], 0), "middle", HEX[k], true);
        out += word(px([3, 27, 30][k]), py(shares([3, 27, 30][k])[k]) + [-4, -8, 24][k], names[k], k === 0 ? "start" : "middle", HEX[k]);
      }
      return out;
    },
  };
})());
