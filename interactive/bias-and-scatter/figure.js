/* A3, chapter 13: two bottles from each group in one chart, a round cloud and a long one; see figure.yaml. */
chbFigure("bias-and-scatter", (function () {
  var W = 460, H = 270, X0 = 36, Y0 = 232, SIDE = 204, LOW = 48, HIGH = 82, MIDDLE = 65, BLUE = "#1D4ED8", ORANGE = "#C2410C";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  /* Luck from a fixed rule: n numbers of a bell curve with middle 0 and scatter 1, the same ones for the same draw. */
  function normals(draw, n) {
    var x = 1000 + 16807 * draw, out = [], k, p, q;
    function u() { x = (16807 * x) % 2147483647; return x / 2147483647; }
    for (k = 0; k < 20; k += 1) u();
    while (out.length < n) { p = u(); q = u(); out.push(Math.sqrt(-2 * Math.log(p)) * Math.cos(2 * Math.PI * q)); }
    return out;
  }
  function cloud(v) {
    var z = normals(v.draw, 3 * v.groups), dots = [], k, g;
    for (k = 0; k < v.groups; k += 1) { g = MIDDLE + v.between * z[3 * k]; dots.push([g + v.inside * z[3 * k + 1], g + v.inside * z[3 * k + 2]]); }
    return dots;
  }
  function spread(list) {
    var m = list.reduce(function (a, b) { return a + b; }, 0) / list.length;
    return Math.sqrt(list.reduce(function (a, b) { return a + (b - m) * (b - m); }, 0) / (list.length - 1));
  }
  function along(dots) { return spread(dots.map(function (d) { return d[0] + d[1]; })); }
  function across(dots) { return spread(dots.map(function (d) { return d[0] - d[1]; })); }
  function px(a) { return X0 + SIDE * (a - LOW) / (HIGH - LOW); }
  function py(b) { return Y0 - SIDE * (b - LOW) / (HIGH - LOW); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var dots = cloud(v), sum = along(dots), gap = across(dots), looksLong = sum >= 1.5 * gap;
      return { in: gap / Math.SQRT2, between: Math.sqrt(Math.max(0, (sum * sum - gap * gap) / 4)), ratio: sum / gap, say: looksLong ? (v.between > 0 ? "long" : "fooled") : v.between > 0 ? "hidden" : "round" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', dots = cloud(v), sum = along(dots), gap = across(dots), k, X = 272, K = 14;
      function bar(y, long, hex, said) {
        return text("num", X + 6, y - 8, said, "start") + '<rect x="' + X + '" y="' + y + '" width="' + t.f2(K * long) + '" height="16" ' + ink("fill", hex) + "/>";
      }
      out += line("ref", px(LOW), py(LOW), px(HIGH), py(HIGH)) + line("grid", px(MIDDLE), py(LOW), px(MIDDLE), py(HIGH)) + line("grid", px(LOW), py(MIDDLE), px(HIGH), py(MIDDLE));
      out += line("axis", X0, Y0, X0 + SIDE, Y0) + line("axis", X0, Y0, X0, Y0 - SIDE);
      for (k = 50; k <= 80; k += 10) out += line("tick", px(k), Y0, px(k), Y0 + 4) + text("num", px(k), Y0 + 17, t.num(k, 0)) + line("tick", X0 - 4, py(k), X0, py(k)) + text("num", X0 - 7, py(k) + 4, t.num(k, 0), "end");
      out += text("num", X0, 16, vi ? "loại nước B, mg/L" : "drink B, mg/L", "start") + text("num", X0 + SIDE / 2, 266, vi ? "loại nước A, mg/L" : "drink A, mg/L");
      dots.forEach(function (d) { out += '<circle cx="' + t.f2(px(d[0])) + '" cy="' + t.f2(py(d[1])) + '" r="3.6" fill-opacity="0.75" ' + ink("fill", BLUE) + "/>"; });
      out += bar(80, sum, ORANGE, vi ? "chiều dài: tổng A + B" : "length: the sums A + B") + bar(146, gap, BLUE, vi ? "bề rộng: hiệu A \u2212 B" : "width: the gaps A \u2212 B");
      return out + line("axis", X, 62, X, 172) + text("num", X + 6, 200, vi ? "độ lệch chuẩn, mô hình" : "standard deviations, a model", "start");
    },
  };
})());
