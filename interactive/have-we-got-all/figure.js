/* Q2, chapter 7: how many valleys of alanine were found after each try, by rule and by chance; see figure.yaml. */
chbFigure("have-we-got-all", (function () {
  var W = 460, H = 280, X0 = 40, X1 = 440, Y0 = 178, Y1 = 28, BLUE = "#1D4ED8", ORANGE = "#B45309", GREY = "#6B7280", RED = "#BE123C";
  /* the valley in which each start ended: data/Q2/alanine-shapes/extract/starts.csv */
  var ENDS = [
    [4, 10, 4, 10, 3, 9, 3, 9, 3, 1, 4, 10, 8, 1, 8, 1, 7, 1, 7, 1, 8, 1, 8, 1, 6, 11, 6, 2, 6, 2, 5, 2, 5, 2, 5, 2],
    [5, 4, 4, 6, 5, 5, 5, 3, 3, 5, 7, 6, 6, 4, 4, 4, 3, 6, 4, 4, 4, 5, 5, 5, 6, 5, 7, 5, 5, 6, 4, 7, 4, 4, 6, 3, 6, 3, 4, 4, 4, 8, 6, 3, 3, 3, 5, 7, 7, 7,
      8, 3, 6, 5, 3, 5, 8, 4, 8, 5, 4, 4, 6, 5, 3, 6, 5, 3, 7, 4, 5, 8, 3, 5, 3, 3, 4, 4, 5, 6, 3, 4, 4, 3, 3, 3, 4, 6, 5, 3, 5, 3, 3, 4, 3, 7, 5, 8, 5, 3],
  ];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function px(n) { return X0 + (X1 - X0) * n / 100; }
  function py(k) { return Y0 - (Y0 - Y1) * k / 12; }
  function counts(ends, n) { var c = [], i; for (i = 0; i < 12; i += 1) c.push(0); for (i = 0; i < Math.min(n, ends.length); i += 1) c[ends[i]] += 1; return c; }
  function found(c) { return c.filter(function (x) { return x > 0; }).length; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ends = ENDS[v.list - 1], n = Math.min(v.tries, ends.length), c = counts(ends, n), last = 0, i, seen = {}, k = found(c);
      for (i = 0; i < n; i += 1) if (!seen[ends[i]]) { seen[ends[i]] = true; last = i + 1; }
      return {
        found: k, once: c.filter(function (x) { return x === 1; }).length, quiet: n - last,
        say: v.list === 1 ? (v.tries < 36 ? "rule-runs" : "rule-ends") : (k < 6 ? "chance-climbs" : n - last < 20 ? "chance-six" : "chance-flat"),
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, k, c, x, col;
      function steps(ends, n) {
        var d = "M" + px(0).toFixed(1) + " " + py(0).toFixed(1), j, seen = {}, h = 0;
        for (j = 0; j < Math.min(n, ends.length); j += 1) {
          d += "L" + px(j + 1).toFixed(1) + " " + py(h).toFixed(1);
          if (!seen[ends[j]]) { seen[ends[j]] = true; h += 1; d += "L" + px(j + 1).toFixed(1) + " " + py(h).toFixed(1); }
        }
        return d;
      }
      out += line("axis", X0, Y0, X1, Y0) + line("axis", X0, Y0, X0, Y1 - 6);
      for (i = 0; i <= 100; i += 20) out += line("tick", px(i), Y0, px(i), Y0 + 5) + text("num", px(i), Y0 + 19, String(i));
      for (i = 0; i <= 12; i += 3) out += line("tick", X0 - 5, py(i), X0, py(i)) + text("num", X0 - 9, py(i) + 4, String(i), "end");
      out += text("num", X1, Y0 + 34, vi ? "số lần thử" : "number of tries", "end") + text("num", 6, 13, vi ? "số dạng khác nhau đã tìm thấy" : "different shapes found", "start");
      for (k = 0; k < 2; k += 1) {
        col = k ? ORANGE : BLUE;
        out += '<path fill="none" d="' + steps(ENDS[k], 100) + '" stroke-width="1.2" stroke-dasharray="2 4" ' + ink("stroke", col) + "/>";
        if (k === v.list - 1) {
          out += '<path fill="none" d="' + steps(ENDS[k], v.tries) + '" stroke-width="2.8" ' + ink("stroke", col) + "/>";
          out += '<circle cx="' + px(Math.min(v.tries, ENDS[k].length)).toFixed(1) + '" cy="' + py(m.found).toFixed(1) + '" r="4.5" ' + ink("fill", col) + "/>";
        }
      }
      out += text("num", px(39), py(11) + 4, vi ? "theo quy tắc, 36 điểm đầu" : "by rule, 36 starts", "start", " " + ink("fill", BLUE)) + text("num", px(100), py(6) + 17, vi ? "ngẫu nhiên, 100 điểm đầu" : "by chance, 100 starts", "end", " " + ink("fill", ORANGE));
      c = counts(ENDS[v.list - 1], v.tries);
      col = v.list === 1 ? BLUE : ORANGE;
      out += text("num", 6, 228, vi ? "mỗi dạng đã gặp mấy lần" : "how often each shape came", "start");
      for (i = 1; i <= 11; i += 1) {
        x = 12 + 39.6 * (i - 1);
        out += '<rect x="' + x.toFixed(1) + '" y="236" width="34" height="24" fill="' + (c[i] ? col : "none") + '" fill-opacity="0.2" stroke-width="' + (c[i] ? 1.6 : 0.8) + '" ' + ink("stroke", c[i] ? col : GREY) + "/>";
        out += text("num", x + 17, 253, c[i] ? String(c[i]) : "\u2212") + text("num", x + 17, 274, String(i), "middle", " " + ink("fill", GREY));
      }
      return out;
    },
  };
})());
