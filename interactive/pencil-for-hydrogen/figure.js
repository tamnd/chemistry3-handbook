/* Q1, chapter 5: the curve of u for one trial energy in the pull of a proton, drawn with the rule of the pencil; see figure.yaml. */
chbFigure("pencil-for-hydrogen", (function () {
  var W = 460, H = 260, HBAR2 = 0.0380998, PULL = 1.439964, FAR = 800, LONG = 2000, X0 = 26, MID = 150, UP = 100, DOWN = 60, PX = 410 / FAR;     // eV nm^2, eV nm, pm

  function pencil(E, step, far) {                               // heights at 0, 1, 2 ... steps; the first height and the first change are 1
    var s = step / 1000, k = s * s / HBAR2, out = [0, 1], change = 1, i, n = Math.round(far / step);
    for (i = 1; i < n; i++) {
      change += k * (-PULL / (i * s) - E) * out[i];
      out.push(out[i] + change);
    }
    return out;
  }
  function cuts(h) {
    var n = 0, i, old = 1;
    for (i = 1; i < h.length; i++) { if (h[i] * old < 0) n += 1; if (h[i] !== 0) old = h[i]; }
    return n;
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = cuts(pencil(v.energy, v.step, LONG)), low = cuts(pencil(v.energy - 0.05, v.step, LONG)), high = cuts(pencil(v.energy + 0.05, v.step, LONG));
      return { nodes: n, turn: 1000 * PULL / -v.energy, say: low !== n || high !== n ? "near" : n % 2 ? "down" : "up" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", h = pencil(v.energy, v.step, FAR), top = 0, i, y, pts = "", dots = "", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', turn = X0 + PX * m.turn;
      for (i = 0; i * v.step <= Math.min(FAR, Math.max(120, m.turn)); i++) top = Math.max(top, h[i], -h[i] * UP / DOWN);      // the hills in the part where a ball could be
      if (turn < X0 + PX * FAR) out += '<rect fill-opacity="0.10" ' + ink("fill", "#475569") + ' x="' + t.f2(turn) + '" y="28" width="' + t.f2(X0 + PX * FAR - turn) + '" height="190"/>' + text("num", X0 + PX * FAR - 4, 22, vi ? "quả bóng không thể tới đây" : "a ball could not be here", "end");
      out += '<line class="axis" x1="' + X0 + '" x2="' + (X0 + PX * FAR + 6) + '" y1="' + MID + '" y2="' + MID + '"/><line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="218" y2="28"/>' + text("lab it", X0 - 12, 40, "u");
      for (i = 0; i <= 8; i++) out += '<line class="tick" x1="' + t.f2(X0 + 100 * i * PX) + '" x2="' + t.f2(X0 + 100 * i * PX) + '" y1="218" y2="222"/>' + text("num", X0 + 100 * i * PX, 234, 100 * i);
      out += '<line class="tick" x1="' + X0 + '" x2="' + (X0 + PX * FAR) + '" y1="218" y2="218"/>' + text("num", X0 + PX * FAR / 2, 250, vi ? "khoảng cách tới hạt nhân, pm" : "distance from the nucleus, pm");
      for (i = 0; i < h.length; i++) {
        y = MID - UP * h[i] / top;
        if (y < 28 || y > 218) break;
        pts += (i ? "L" : "M") + t.f2(X0 + PX * v.step * i) + " " + t.f2(y);
        if (v.step === 10) dots += "M" + t.f2(X0 + PX * v.step * i) + " " + t.f2(y) + "h0";
      }
      return out + '<path fill="none" stroke-width="2" ' + ink("stroke", "#1D4ED8") + ' d="' + pts + '"/>' + (dots ? '<path fill="none" stroke-width="4" stroke-linecap="round" ' + ink("stroke", "#1D4ED8") + ' d="' + dots + '"/>' : "");
    },
  };
})());
