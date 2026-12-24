/* I1, chapter 12: the price of the electron and the loss of the crystal, for six noble gases. See figure.yaml. */
chbFigure("place-your-bet", (function () {
  var W = 440, H = 214, EV = 96.48533212, OXYGEN = 12.0697, UP = "#0284C7", CRYSTAL = "#B45309", MARK = "#0F6868", BAD = "#BE123C";
  var GAS = [["He", 24.587389], ["Ne", 21.564541], ["Ar", 15.7596], ["Kr", 13.9996], ["Xe", 12.1298], ["Rn", 10.7485]];
  var X0 = 14, X1 = 426, LOW = -200, HIGH = 1400, FOOT = 184;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, at, cls) { return '<text class="' + (cls || "lab") + '" text-anchor="' + (at || "start") + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function X(e) { return X0 + (X1 - X0) * (e - LOW) / (HIGH - LOW); }
  function lattice(r) { return 242760 / r * (1 - 34.5 / r); }
  function bar(a, b, y, hex) { return '<rect x="' + Math.min(X(a), X(b)).toFixed(1) + '" y="' + y + '" width="' + Math.max(1.5, Math.abs(X(b) - X(a))).toFixed(1) + '" height="16" style="fill-opacity:0.75;' + ink("fill", hex) + '"/>'; }
  function post(e, a, b, style) { return '<line x1="' + X(e).toFixed(1) + '" y1="' + a + '" x2="' + X(e).toFixed(1) + '" y2="' + b + '" style="' + style + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = (GAS[v.who][1] - OXYGEN) * EV, loss = lattice(v.far) - lattice(v.far * (1 + v.wider / 100)), end = e + loss;
      return { electron: e, loss: loss, end: end, say: end <= 0 ? "lower" : end <= 60 ? "near" : "far" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", hex = m.say === "far" ? BAD : MARK, i, right = m.electron > 700, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function name(e, y, s) { return right ? word(X(Math.min(m.electron, 0)) + 6, y, s) : word(X(Math.max(e, 0)) + 10, y, s); }
      for (i = 0; i <= 1200; i += 400) {
        out.push(post(i, 24, FOOT, i ? "stroke:var(--rule, #d4d4d4);stroke-width:1" : "stroke:var(--ink, #1a1a1a);stroke-width:1.6;stroke-dasharray:5 3"));
        out.push(word(X(i), FOOT + 14, (i ? "+" : "") + t.num(i, 0), "middle", "num"));
      }
      out.push(word(X1, FOOT + 14, "kJ/mol", "end", "num"));
      out.push(word(X(0) + 6, 18, vi ? "đường đứt: con đường của oxygen" : "dashed line: the way of oxygen"));
      out.push(bar(0, m.electron, 52, UP));
      out.push(bar(m.electron, m.end, 94, CRYSTAL));
      out.push(post(m.electron, 52, 110, ink("stroke", UP) + ";stroke-width:1"));
      out.push(post(m.end, 94, 158, ink("stroke", hex) + ";stroke-width:1"));
      out.push('<circle cx="' + X(m.end).toFixed(1) + '" cy="158" r="7" style="' + ink("fill", hex) + '"/>');
      out.push(name(m.electron, 46, (vi ? "electron của " : "the electron of ") + GAS[v.who][0]));
      out.push(right ? word(X(m.electron) - 8, 106, vi ? "tinh thể rộng hơn" : "the wider crystal", "end") : name(m.end, 106, vi ? "tinh thể rộng hơn" : "the wider crystal"));
      out.push(word(right ? X(m.end) - 14 : X(Math.max(m.end, 0)) + 14, 162, GAS[v.who][0] + ": " + (m.end < 0 ? "−" : "+") + t.num(Math.abs(m.end), 0) + " kJ/mol", right ? "end" : "start"));
      return out.join("");
    }
  };
})());
