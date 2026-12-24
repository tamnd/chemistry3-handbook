/* P6, chapter 2: the share of its ways that a store of N places with N packets keeps, packet by packet; see figure.yaml.
   The ways are (N+M-1)!/(M!(N-1)!), so one packet less leaves the share M/(N+M-1). The colours are those of figs/P6/_p6.py. */
chbFigure("bigger-store", (function () {
  var W = 400, H = 214, LEFT = 46, RIGHT = 380, TOP = 34, FOOT = 164, POINT = "#0F6868";
  function css(kind, hex, part) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " " + part + '%, var(--paper, #ffffff))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function kept(n, j) { return (n - j + 1) / (2 * n - j); }
  function X(j) { return LEFT + 34 + (RIGHT - LEFT - 68) * (j - 1) / 3; }
  function Y(s) { return FOOT - (FOOT - TOP) * s / 0.6; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.places, a = kept(n, 1), b = kept(n, 4);
      return { first: a, fourth: b, left: a * kept(n, 2) * kept(n, 3) * b, say: n < 20 ? "small" : n < 100 ? "middle" : "large" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = v.places, out = [], j, y;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 0.25, 0.5].forEach(function (s) {
        out.push('<line class="axis" x1="' + (LEFT - 4) + '" y1="' + t.f2(Y(s)) + '" x2="' + LEFT + '" y2="' + t.f2(Y(s)) + '"/>');
        out.push(text("num", LEFT - 7, Y(s) + 4, vi ? String(s).replace(".", ",") : s, "end"));
      });
      out.push('<line x1="' + LEFT + '" y1="' + t.f2(Y(0.5)) + '" x2="' + RIGHT + '" y2="' + t.f2(Y(0.5)) + '" stroke="#6B7280" stroke-width="1" stroke-dasharray="5 4"/>');
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + FOOT + '" x2="' + RIGHT + '" y2="' + FOOT + '"/>');
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + TOP + '" x2="' + LEFT + '" y2="' + FOOT + '"/>');
      for (j = 1; j < 5; j++) {
        y = Y(kept(n, j));
        out.push('<rect x="' + t.f2(X(j) - 22) + '" y="' + t.f2(y) + '" width="44" height="' + t.f2(FOOT - y) + '" ' + css("fill", POINT, 35) + "/>");
        out.push('<circle cx="' + t.f2(X(j)) + '" cy="' + t.f2(y) + '" r="4" fill="' + POINT + '"/>');
        out.push(text("num", X(j), FOOT + 15, vi ? j : j + ["st", "nd", "rd", "th"][j - 1]));
      }
      out.push(text("lab", (LEFT + RIGHT) / 2, FOOT + 34, vi ? "gói mà phân tử lấy đi" : "packet that the molecule takes"));
      out.push(text("lab", 8, 16, vi ? "phần số cách mà kho còn giữ" : "share of its ways that the store keeps", "start"));
      out.push(text("lab", RIGHT, 16, n + (vi ? " chỗ" : " places"), "end"));
      return out.join("");
    }
  };
})());
