/* P3, chapter 13: ammonia at balance against the pressure for a temperature that the reader chooses; see figure.yaml. */
chbFigure("press-ammonia", (function () {
  var W = 420, H = 260, X0 = 46, X1 = 350, Y0 = 216, Y1 = 26, LINE = "#B45309";
  // ln K at 300, 325, ... 550 °C, from the JANAF tables (1998)
  var LNK = [-5.403, -6.3007, -7.1322, -7.9049, -8.6245, -9.296, -9.9238, -10.5122, -11.0651, -11.5861, -12.0779];
  function share(t, p) {
    var q = Math.sqrt(27) / 16 * p * 1.01325 * Math.exp(LNK[Math.round((t - 300) / 25)] / 2);
    return 100 * (1 + 2 * q - Math.sqrt(1 + 4 * q)) / (2 * q);
  }
  function X(p) { return X0 + (X1 - X0) * p / 300; }
  function Y(y) { return Y0 - (Y0 - Y1) * y / 70; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function seg(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function curve(s, t) {
    var out = [t.f2(X(0)) + "," + t.f2(Y(0))], p;
    for (p = 3; p <= 300; p += 3) out.push(t.f2(X(p)) + "," + t.f2(Y(share(s, p))));
    return out.join(" ");
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var y = share(v.t, v.p), left = 100 - y;
      return { y: y, k: 1e5 * Math.exp(LNK[Math.round((v.t - 300) / 25)]), left: left, say: y < 5 ? "little" : y < 30 ? "some" : "much" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [0, 10, 20, 30, 40, 50, 60, 70].forEach(function (y) { out.push(seg(y ? "grid" : "axis", X0, Y(y), X1, Y(y)), text("num", X0 - 6, Y(y) + 4, String(y), "end")); });
      [0, 50, 100, 150, 200, 250, 300].forEach(function (p) { out.push(seg("tick", X(p), Y0, X(p), Y0 + 4), text("num", X(p), Y0 + 16, String(p))); });
      out.push(seg("axis", X0, Y0, X0, Y1 - 4), text("lab", 8, 14, vi ? "amoniac, phần trăm" : "ammonia, percent", "start"), text("lab", X1, Y0 + 34, vi ? "áp suất, atm" : "pressure, atm", "end"));
      [300, 400, 500].forEach(function (s) { out.push('<polyline class="ref" fill="none" points="' + curve(s, t) + '"/>', text("num", X1 + 5, Y(share(s, 300)) + 4, s + " °C", "start")); });
      out.push('<polyline fill="none" stroke-width="2.4" ' + ink("stroke", LINE) + ' points="' + curve(v.t, t) + '"/>');
      out.push('<path class="ref" fill="none" d="M' + X0 + " " + t.f2(Y(m.y)) + "H" + t.f2(X(v.p)) + "V" + Y0 + '"/>');
      out.push('<circle r="5.5" ' + ink("fill", LINE) + ' cx="' + t.f2(X(v.p)) + '" cy="' + t.f2(Y(m.y)) + '"/>');
      return out.join("");
    },
  };
})());
