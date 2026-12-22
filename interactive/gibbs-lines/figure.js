/* P2, chapter 4: the enthalpy change (level, orange) and T times the entropy change (through zero, accent) against the
   temperature. The thick bar at the chosen temperature is the gap, the Gibbs energy. The energy axis grows and shrinks with
   the lines. */
chbFigure("gibbs-lines", (function () {
  var W = 400, H = 230, X0 = 46, X1 = 350, Y0 = 200, Y1 = 26, END = 600, HOT = "#c2681c";

  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (more || "") + ">" + s + "</text>";
  }
  function nice(x) {                                   // the next round number for a tick: 1, 2 or 5 times a power of ten
    var p = Math.pow(10, Math.floor(Math.log(x) / Math.LN10 + 1e-9)), r = x / p;
    return p * (r <= 1.0001 ? 1 : r <= 2 ? 2 : r <= 5 ? 5 : 10);
  }
  function X(t) { return X0 + (X1 - X0) * t / END; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ts = v.t * v.s / 1000, both = v.h * v.s > 0, turn = v.s ? 1000 * v.h / v.s : NaN;
      return { ts: ts, g: v.h - ts, turn: both ? turn : 0, both: both,
        say: both ? (v.h > 0 ? "hot" : "cold") : v.h < 0 || (v.h === 0 && v.s > 0) ? "always" : v.h === 0 && v.s === 0 ? "zero" : "never" };
    },
    draw: function (v, m, t) {
      var out = [], end = END * v.s / 1000;
      var lo = Math.min(0, v.h, end), hi = Math.max(0, v.h, end), room = Math.max(hi - lo, 1);
      var step = nice(room / 4), k, y, xt = X(v.t);
      lo -= 0.06 * room; hi += 0.06 * room;
      function Y(e) { return Y0 - (Y0 - Y1) * (e - lo) / (hi - lo); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (k = Math.ceil(lo / step); k * step <= hi; k++) {
        y = Y(k * step);
        out.push('<line class="tick" x1="' + (X0 - 4) + '" y1="' + t.f2(y) + '" x2="' + X0 + '" y2="' + t.f2(y) + '"/>',
          text("num", X0 - 7, y + 3.5, t.num(k * step, step < 1 ? 1 : 0), "end"));
      }
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y1 + '" x2="' + X0 + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + t.f2(Y(0)) + '" x2="' + X1 + '" y2="' + t.f2(Y(0)) + '"/>');
      [0, 200, 400, 600].forEach(function (s) {
        out.push('<line class="tick" x1="' + X(s) + '" y1="' + Y0 + '" x2="' + X(s) + '" y2="' + (Y0 + 4) + '"/>', text("num", X(s), Y0 + 16, s));
      });
      out.push(text("lab", X1 + 16, Y0 + 16, "K", "start"), text("lab", X0 - 4, 14, "kJ/mol"));
      out.push('<line stroke="' + HOT + '" stroke-width="1.8" x1="' + X0 + '" y1="' + t.f2(Y(v.h)) + '" x2="' + X1 + '" y2="' + t.f2(Y(v.h)) + '"/>');
      out.push('<line class="path" x1="' + X0 + '" y1="' + t.f2(Y(0)) + '" x2="' + X1 + '" y2="' + t.f2(Y(end)) + '"/>');
      // the two names at the right end, kept apart when the lines come close
      var yh = Y(v.h) + 4, ys = Y(end) + 4;
      if (Math.abs(yh - ys) < 13) { y = (yh + ys) / 2; k = yh < ys ? -6.5 : 6.5; yh = y + k; ys = y - k; }
      out.push(text("lab", X1 + 5, yh, "Δ<tspan font-style=\"italic\">H</tspan>", "start", ' style="fill:' + HOT + '"'));
      out.push(text("lab", X1 + 5, ys, "<tspan font-style=\"italic\">T</tspan> Δ<tspan font-style=\"italic\">S</tspan>", "start"));
      if (m.both && m.turn <= END) {
        out.push('<circle class="fill-a" cx="' + t.f2(X(m.turn)) + '" cy="' + t.f2(Y(v.h)) + '" r="3.4"/>',
          '<line class="ref" x1="' + t.f2(X(m.turn)) + '" y1="' + t.f2(Y(v.h)) + '" x2="' + t.f2(X(m.turn)) + '" y2="' + Y0 + '"/>');
      }
      out.push('<line stroke="currentColor" stroke-width="4" x1="' + t.f2(xt) + '" y1="' + t.f2(Y(v.h)) + '" x2="' + t.f2(xt) + '" y2="' + t.f2(Y(m.ts)) + '"/>');
      out.push(text("lab", (X0 + X1) / 2, 14, "Δ<tspan font-style=\"italic\">G</tspan> = " + t.num(m.g, 2) + " kJ/mol"));
      return out.join("");
    },
  };
})());
