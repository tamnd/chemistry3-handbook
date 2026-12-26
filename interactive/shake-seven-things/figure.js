/* A3, chapter 13: seven switches in eight runs, and one switch at a time with four results against four; see figure.yaml. */
chbFigure("shake-seven-things", (function () {
  var W = 460, H = 270, X0 = 34, X1 = 236, Y0 = 232, Y1 = 28, LOW = 80, HIGH = 116, MIDDLE = 98, LETTERS = "ABCDEFG", BLUE = "#1D4ED8", RED = "#BE123C", GREY = "#6B7280";
  var PLAN = ["++++----", "++--++--", "+-+-+-+-", "++----++", "+-+--+-+", "+--++--+", "+--+-++-"];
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
  function sign(k, run) { return PLAN[k].charAt(run) === "+" ? 1 : -1; }
  function results(v) {
    return normals(v.draw, 8).map(function (z, j) { return MIDDLE + v.filter / 2 * sign(6, j) + v.both / 2 * sign(0, j) * sign(1, j) + v.scatter * z; });
  }
  function effect(k, list) { return list.reduce(function (a, r, j) { return a + sign(k, j) * r; }, 0) / 4; }
  function px(run) { return X0 + (X1 - X0) * run / 9; }
  function py(r) { return Y0 - (Y0 - Y1) * (r - LOW) / (HIGH - LOW); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = effect(v.switch - 1, results(v)), border = 2 * v.scatter / Math.SQRT2, isFilter = v.switch === 7 && v.filter > 0;
      return { effect: e, border: border, say: Math.abs(e) <= border ? (isFilter ? "missed" : "none") : isFilter ? "real" : v.switch === 4 && v.both > 0 ? "wrong" : "luck" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', list = results(v), at = v.switch - 1, all = list.reduce(function (a, b) { return a + b; }, 0) / 8, ZERO = 356, K = 7, k, e, y;
      out += line("axis", X0, Y0, X1, Y0) + line("axis", X0, Y0, X0, Y1);
      for (k = 80; k <= 110; k += 10) out += line("tick", X0 - 4, py(k), X0, py(k)) + text("num", X0 - 7, py(k) + 4, t.num(k, 0), "end");
      for (k = 1; k <= 8; k += 1) out += line("tick", px(k), Y0, px(k), Y0 + 4) + text("num", px(k), Y0 + 17, t.num(k, 0));
      out += line("", X0, py(all + m.effect / 2), X1, py(all + m.effect / 2), ' stroke-width="1.8" ' + ink("stroke", BLUE)) + line("", X0, py(all - m.effect / 2), X1, py(all - m.effect / 2), ' stroke-width="1.8" stroke-dasharray="5 3" ' + ink("stroke", BLUE));
      list.forEach(function (r, j) {
        out += '<circle cx="' + t.f2(px(j + 1)) + '" cy="' + t.f2(py(r)) + '" r="5" stroke-width="2" ' + (sign(at, j) > 0 ? ink("fill", BLUE) : 'class="bg" style="stroke:' + BLUE + '"') + "/>";
      });
      out += text("num", X0, 16, vi ? "kết quả, mg/L" : "result, mg/L", "start") + text("num", (X0 + X1) / 2, 266, (vi ? "lần chạy; điểm đầy: " : "run; full dot: ") + LETTERS.charAt(at) + (vi ? " như thường" : " as usual"));
      out += '<rect fill="' + GREY + '" fill-opacity="0.22" x="' + t.f2(ZERO - K * m.border) + '" y="' + Y1 + '" width="' + t.f2(2 * K * m.border) + '" height="' + (Y0 - Y1) + '"/>';
      for (k = 0; k < 7; k += 1) {
        e = effect(k, list); y = Y1 + 15 + 29 * k;
        out += '<rect x="' + t.f2(ZERO + K * Math.min(0, e)) + '" y="' + (y - 7) + '" width="' + t.f2(K * Math.abs(e)) + '" height="14" ' + ink("fill", Math.abs(e) > m.border ? RED : GREY) + "/>";
        out += text("num", 262, y + 4, (k === at ? "\u25b6 " : "") + LETTERS.charAt(k), "end");
      }
      out += line("axis", ZERO, Y1, ZERO, Y0) + text("num", ZERO, 16, vi ? "bảy ảnh hưởng, mg/L" : "the seven effects, mg/L");
      for (k = -10; k <= 10; k += 5) out += line("tick", ZERO + K * k, Y0, ZERO + K * k, Y0 + 4) + text("num", ZERO + K * k, Y0 + 17, t.num(k, 0));
      return out + text("num", ZERO, 266, vi ? "vùng xám: chưa vượt ranh giới" : "grey: below the border");
    },
  };
})());
