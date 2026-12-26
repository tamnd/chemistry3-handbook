/* B1, chapter 2: the buffer of blood after an acid, in a closed and in an open bottle; see figure.yaml. */
chbFigure("blood-two-ways", (function () {
  var W = 440, H = 260, X0 = 44, X1 = 280, Y0 = 208, Y1 = 30, LOW = 5.8, HIGH = 7.8, PKA = 6.1, BASE = "#1D4ED8", GAS = "#6B7280", OPEN = "#0F6868", SHUT = "#B45309";
  function gas(v, acid, open) { return open ? v.gas : v.gas + acid; }
  function ph(v, acid, open) { return PKA + Math.log10((v.base - acid) / gas(v, acid, open)); }
  function X(a) { return X0 + (X1 - X0) * a / 10; }
  function Y(p) { return Y0 - (Y0 - Y1) * (p - LOW) / (HIGH - LOW); }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function seg(c, a, b, d, e) {
    return '<line class="' + c + '" x1="' + a.toFixed(2) + '" y1="' + b.toFixed(2) + '" x2="' + d.toFixed(2) + '" y2="' + e.toFixed(2) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var now = ph(v, v.acid, v.open), left = v.base - v.acid, g = gas(v, v.acid, v.open);
      return { ph: now, ratio: left / g, say: v.acid === 0 ? "start" : v.open ? "open" : "closed" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, k;
      for (i = 0; i <= 4; i++) {
        k = 6 + 0.5 * i;
        if (k > HIGH) break;
        out.push(seg("grid", X0, Y(k), X1, Y(k)), text("num", X0 - 6, Y(k) + 3.5, t.num(k, 1), "end"));
      }
      for (i = 0; i <= 10; i += 2) out.push(seg("axis", X(i), Y0, X(i), Y0 + 4), text("num", X(i), Y0 + 16, i));
      out.push(seg("axis", X0, Y0, X1, Y0), seg("axis", X0, Y0, X0, Y1));
      out.push(text("lab", X0 - 6, 16, "pH", "end"));
      out.push(text("lab", (X0 + X1) / 2, Y0 + 34, vi ? "acid đã thêm, mmol/L" : "acid added, mmol/L"));
      [1, 0].forEach(function (open) {
        var pts = [], j;
        for (j = 0; j <= 100; j++) pts.push(t.f2(X(j / 10)) + "," + t.f2(Y(ph(v, j / 10, open))));
        out.push('<polyline fill="none" stroke="' + (open ? OPEN : SHUT) + '" stroke-width="' + (open === v.open ? 2.8 : 1.2) + '"' + (open ? "" : ' stroke-dasharray="6 3"') + ' points="' + pts.join(" ") + '"/>');
      });
      out.push('<circle r="5" cx="' + t.f2(X(v.acid)) + '" cy="' + t.f2(Y(m.ph)) + '" fill="' + (v.open ? OPEN : SHUT) + '" stroke="currentColor"/>');
      // two columns: what is in the bottle, 4 px for each mmol/L
      var left = v.base - v.acid, g = gas(v, v.acid, v.open), foot = Y0;
      [[336, left, BASE, "HCO₃⁻"], [396, g, GAS, "CO₂"]].forEach(function (c) {
        out.push('<rect x="' + (c[0] - 16) + '" y="' + t.f2(foot - 4.4 * c[1]) + '" width="32" height="' + t.f2(4.4 * c[1]) + '" fill="' + c[2] + '" fill-opacity="0.75" stroke="' + c[2] + '"/>');
        out.push(text("num", c[0], foot - 4.4 * c[1] - 6, t.num(c[1], 1)), text("num", c[0], foot + 16, c[3]));
      });
      out.push(seg("axis", 312, foot, 420, foot), text("lab", 366, Y0 + 34, "mmol/L"));
      out.push(text("lab", 366, 16, v.open ? (vi ? "bình mở" : "open bottle") : (vi ? "bình đóng" : "closed bottle")));
      return out.join("");
    }
  };
})());
