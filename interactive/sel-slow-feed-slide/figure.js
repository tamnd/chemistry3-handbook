/* T6, chapter 3: one mole of D for each litre is fed to two moles of A. The level of D over the time, and what becomes of D. See figure.yaml. */
chbFigure("sel-slow-feed-slide", (function () {
  var W = 460, H = 270, X0 = 50, X1 = 375, Y0 = 220, Y1 = 40, END = 60, TOP = 0.2, PARTS = 4000, GREEN = "#0F6868", OCHRE = "#B7791F", COAL = "#57534E";
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function run(over) {
    var a = 2, d = over ? 0 : 1, b = 0, h = END / PARTS, i, u, p, q, s, z, top = d, fast = a * d, rows = [[0, d]];
    function slope(u, a, d) {
      var r = a * d, w = 4 * d * d;
      return [-r, (over && u < over - 1e-9 ? 1 / over : 0) - r - w, r];
    }
    for (i = 0; i < PARTS; i++) {
      u = i * h;
      p = slope(u, a, d);
      q = slope(u + h / 2, a + h / 2 * p[0], d + h / 2 * p[1]);
      s = slope(u + h / 2, a + h / 2 * q[0], d + h / 2 * q[1]);
      z = slope(u + h * 0.999, a + h * s[0], d + h * s[1]);
      a += h / 6 * (p[0] + 2 * q[0] + 2 * s[0] + z[0]);
      d += h / 6 * (p[1] + 2 * q[1] + 2 * s[1] + z[1]);
      b += h / 6 * (p[2] + 2 * q[2] + 2 * s[2] + z[2]);
      top = Math.max(top, d);
      fast = Math.max(fast, a * d);
      if (i < 200 || i % 5 === 4) rows.push([u + h, d]);
    }
    return { b: b, top: top, fast: fast, rows: rows };
  }
  function sx(u) { return X0 + (X1 - X0) * u / END; }
  function sy(p) { return Y0 - (Y0 - Y1) * p / TOP; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = run(v.over);
      return { share: 100 * r.b, top: r.top, fast: r.fast, say: v.over === 0 ? "once" : r.b < 0.9 ? "quick" : "slow" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", r = run(v.over).rows, k, d = "", cut = Y0 - (Y0 - Y1) * m.share / 100;
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      for (k = 0; k <= 4; k++) {
        out += '<line class="grid" x1="' + X0 + '" y1="' + t.f2(sy(k / 20)) + '" x2="' + X1 + '" y2="' + t.f2(sy(k / 20)) + '"/>';
        out += '<text class="num" x="' + (X0 - 7) + '" y="' + t.f2(sy(k / 20) + 4) + '" text-anchor="end">' + t.num(k / 20, 2) + "</text>";
      }
      for (k = 0; k <= END; k += 10) out += '<text class="num" x="' + t.f2(sx(k)) + '" y="' + (Y0 + 17) + '" text-anchor="middle">' + k + "</text>";
      if (v.over) out += '<rect x="' + X0 + '" y="' + (Y0 - 5) + '" width="' + t.f2(sx(v.over) - X0) + '" height="5" style="fill:' + GREEN + ';fill-opacity:.35"/>';
      out += '<path class="axis" d="M' + X0 + " " + Y1 + "V" + Y0 + "H" + X1 + '" fill="none"/>';
      for (k = 0; k < r.length; k++) if (r[k][1] <= TOP) d += (d ? "L" : "M") + t.f2(sx(r[k][0])) + " " + t.f2(sy(r[k][1]));
      out += '<path d="' + d + '" fill="none" stroke-width="2.4" style="stroke:' + ink(GREEN) + '"/>';
      if (!v.over) out += '<text class="lab" x="' + (X0 + 22) + '" y="' + (Y1 + 26) + '" text-anchor="start">' + (vi ? "bắt đầu từ 1, cao hơn hình này" : "starts at 1, far above this picture") + "</text>";
      out += '<rect x="400" y="' + Y1 + '" width="40" height="' + t.f2(cut - Y1) + '" style="fill:' + COAL + ";fill-opacity:.5;stroke:" + ink(COAL) + '"/>';
      out += '<rect x="400" y="' + t.f2(cut) + '" width="40" height="' + t.f2(Y0 - cut) + '" style="fill:' + OCHRE + ";fill-opacity:.55;stroke:" + ink(OCHRE) + '"/>';
      out += '<text class="lab" x="420" y="' + t.f2((cut + Y0) / 2 + 4) + '" text-anchor="middle">B</text>';
      out += '<text class="lab" x="420" y="' + (Y0 + 17) + '" text-anchor="middle">' + (vi ? "D đi đâu" : "fate of D") + "</text>";
      out += '<text class="lab" x="' + X0 + '" y="20" text-anchor="start">' + (vi ? "nồng độ D, mol/L" : "level of D, mol/L") + "</text>";
      out += '<text class="lab" x="' + X1 + '" y="' + (Y0 + 37) + '" text-anchor="end">' + (vi ? "thời gian, phút" : "time, min") + "</text>";
      return out;
    }
  };
})());
