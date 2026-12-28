/* B1, chapter 3: a chain of three amino acids and its mean charge against the pH. Each row: the letters, the pKa of the side chain in a chain
   (0: no group), 1 when the group is positive with its proton, and the colour of the group. See figure.yaml. */
chbFigure("peptide-builder", (function () {
  var W = 440, H = 250, X0 = 160, X1 = 424, Y0 = 212, Y1 = 22, TOP = 4.2, COL = ["#6B7280", "#B45309", "#4D7C0F", "#1D4ED8", "#BE123C"];
  var ACID = 3.67, AMINO = 8.0, KEYS = ["one", "two", "three"];
  var ROWS = [["Ala", 0, 0, 1], ["Asp", 3.67, 0, 4], ["Glu", 4.25, 0, 4], ["His", 6.54, 1, 2], 
    ["Cys", 8.55, 0, 2], ["Tyr", 9.84, 0, 2], ["Lys", 10.4, 1, 3], ["Arg", 12.3, 1, 3]];

  function full(ph, pka) { return 1 / (1 + Math.pow(10, ph - pka)); }
  function rows(v) { return KEYS.map(function (k) { return ROWS[v[k] - 1]; }); }
  function charge(r, ph) {
    return r.reduce(function (s, a) { return a[1] ? s + full(ph, a[1]) - (a[2] ? 0 : 1) : s; }, full(ph, AMINO) + full(ph, ACID) - 1);
  }
  function zero(r) {
    for (var low = 0, high = 14, i = 0, mid; i < 60; i++) {
      mid = (low + high) / 2;
      if (charge(r, mid) > 0) low = mid;
      else high = mid;
    }
    return low;
  }
  function X(p) { return X0 + (X1 - X0) * p / 14; }
  function Y(q) { return Y0 - (Y0 - Y1) * (q + TOP) / (2 * TOP); }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function seg(c, a, b, d, e) {
    return '<line class="' + c + '" x1="' + X(a).toFixed(2) + '" y1="' + Y(b).toFixed(2) + '" x2="' + X(d).toFixed(2) + '" y2="' + Y(e).toFixed(2) + '"/>';
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = rows(v), q = charge(r, v.ph);
      return { charge: q, zero: zero(r), say: Math.abs(q) < 0.1 ? "zero" : q > 0 ? "plus" : "minus" };
    },
    draw: function (v, m, t) {
      var r = rows(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, pts = [];
      out.push('<line stroke="currentColor" stroke-opacity="0.5" stroke-width="3" x1="24" x2="112" y1="108" y2="108"/>');
      r.forEach(function (a, k) {
        var x = 24 + 44 * k, share = a[1] ? full(v.ph, a[1]) : 0, q = a[1] ? share - (a[2] ? 0 : 1) : 0;
        out.push('<circle cx="' + x + '" cy="108" r="14" fill="' + COL[a[3]] + '" stroke="' + COL[a[3]] + '"/>');
        out.push(text("num", x, 138, a[0]));
        out.push(text("num", x, 86, Math.abs(q) < 0.005 ? "0" : (q > 0 ? "+" : "−") + Math.abs(q).toFixed(2)));
      });
      out.push(text("num", 68, 62, t.lang === "vi" ? "điện tích mạch bên" : "charge of the side chain"));
      for (i = -4; i <= 4; i += 2) {
        out.push(seg("grid", 0, i, 14, i));
        out.push(text("num", X0 - 5, Y(i) + 3.5, i > 0 ? "+" + i : i < 0 ? "−" + -i : "0", "end"));
      }
      for (i = 0; i <= 14; i += 2) out.push(text("num", X(i), Y0 + 14, i));
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      out.push(seg("axis", 0, 0, 14, 0));
      out.push(text("lab", X1, Y0 + 30, "pH", "end"));
      out.push(text("lab", X0, Y1 - 6, t.lang === "vi" ? "điện tích trung bình" : "mean charge", "start"));
      for (i = 0; i <= 280; i++) pts.push(t.f2(X(i / 20)) + "," + t.f2(Y(charge(r, i / 20))));
      out.push(seg("alt", v.ph, -TOP, v.ph, TOP));
      out.push('<polyline fill="none" stroke="currentColor" stroke-width="2" points="' + pts.join(" ") + '"/>');
      out.push('<circle fill="none" stroke="currentColor" stroke-width="1.5" r="5" cx="' + t.f2(X(m.zero)) + '" cy="' + t.f2(Y(0)) + '"/>');
      out.push('<circle fill="currentColor" r="4" cx="' + t.f2(X(v.ph)) + '" cy="' + t.f2(Y(m.charge)) + '"/>');
      return decimals(out.join(""), t);
    }
  };
})());
