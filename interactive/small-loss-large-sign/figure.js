/* B2, chapter 13: ATP, ADP and AMP when a part of the ATP is lost. ATP x AMP = ADP^2, and the three together stay 2.00 mmol/L.
   The still twin is figs/B2/b2-13-small-loss-large-sign.py. */
chbFigure("small-loss-large-sign", (function () {
  var W = 440, H = 280, STORE = 2.0, START = 1.85, X0 = 46, X1 = 300, Y0 = 236, TOP = 34, HIGH = 12;
  var INKS = { atp: "#86198F", adp: "#1D4ED8", amp: "#BE123C" }, NAMES = [["atp", "ATP"], ["adp", "ADP"], ["amp", "AMP"]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))'; }
  function store(loss) {
    var t = START * (1 - loss / 100), d = (Math.sqrt(1 + 4 * (STORE - t) / t) - 1) * t / 2;
    return { atp: t, adp: d, amp: d * d / t };
  }
  function times(loss) { var a = store(0), b = store(loss); return { atp: b.atp / a.atp, adp: b.adp / a.adp, amp: b.amp / a.amp }; }
  function px(x) { return X0 + (X1 - X0) * x / 20; }
  function py(y) { return Y0 - (Y0 - TOP) * y / HIGH; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = store(v.loss), k = times(v.loss);
      return { atp: b.atp, adp: b.adp, amp: b.amp, more: k.amp, say: v.loss === 0 ? "start" : k.amp < 4 ? "small" : "loud" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", f2 = t.f2, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, d, now = times(v.loss);
      for (k = 0; k <= HIGH; k += 2) {
        out.push('<line x1="' + X0 + '" y1="' + f2(py(k)) + '" x2="' + X1 + '" y2="' + f2(py(k)) + '" stroke-width="0.7" style="' + ink("stroke", "#C5CAD1") + '"/>');
        out.push('<text class="num" x="' + (X0 - 8) + '" y="' + f2(py(k) + 4) + '" text-anchor="end">' + k + "</text>");
      }
      for (k = 0; k <= 20; k += 5) out.push('<text class="num" x="' + f2(px(k)) + '" y="' + (Y0 + 17) + '" text-anchor="middle">' + k + "</text>");
      out.push('<text class="lab" x="' + (X0 - 34) + '" y="18">' + (vi ? "gấp mấy lần lúc đầu" : "times the start") + "</text>");
      out.push('<text class="lab" x="' + f2((X0 + X1) / 2) + '" y="' + (Y0 + 37) + '" text-anchor="middle">' + (vi ? "ATP mất đi, phần trăm" : "loss of ATP, percent") + "</text>");
      NAMES.forEach(function (n) {
        d = "";
        for (k = 0; k <= 40; k++) d += (k ? "L" : "M") + f2(px(k / 2)) + " " + f2(py(times(k / 2)[n[0]]));
        out.push('<path d="' + d + '" fill="none" stroke-width="2.2" style="' + ink("stroke", INKS[n[0]]) + '"/>');
        out.push('<circle cx="' + f2(px(v.loss)) + '" cy="' + f2(py(now[n[0]])) + '" r="5" style="' + ink("fill", INKS[n[0]]) + '"/>');
        out.push('<text class="lab" x="' + (X1 + 8) + '" y="' + f2(py(times(20)[n[0]]) + 4) + '" style="' + ink("fill", INKS[n[0]]) + '">' + n[1] + "</text>");
      });
      return out.join("");
    },
  };
})());
