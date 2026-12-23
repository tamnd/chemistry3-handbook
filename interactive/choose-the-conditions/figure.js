/* A1, chapter 7: two metals in a glass, and which one takes the EDTA at a pH, with or without a mask; see figure.yaml. */
chbFigure("choose-the-conditions", (function () {
  var W = 420, H = 260, X0 = 120, X1 = 400, LOW = -8, TOP = 18, PKA = [0, 1.5, 2, 2.66, 6.16, 10.24];
  var LOGK = { Mg: 8.79, Ca: 10.69, Zn: 16.5, Al: 16.3 }, ION = { Mg: "Mg²⁺", Ca: "Ca²⁺", Zn: "Zn²⁺", Al: "Al³⁺" };
  var INK = { Mg: "#0F766E", Ca: "#1D4ED8", Zn: "#475569", Al: "#7E22CE" }, GLASS = [["Ca", "Mg"], ["Zn", "Mg"], ["Zn", "Al"]];
  // From this pH on the metal is taken as gone from the water, as its hydroxide. For magnesium: with 0.9 mmol/L less than a
  // thousandth stays from pH 11.44. For zinc and aluminium the chapter uses no pH above 7 without another partner.
  var SOLID = { Mg: 11.45, Ca: 99, Zn: 7, Al: 7 };
  var WORDS = { answers: ["answers", "trả lời"], silent: ["silent", "im lặng"], half: ["takes a few", "lấy một ít"], solid: ["a solid", "chất rắn"], masked: ["masked", "bị che"] };
  function loga(ph) {
    var sum = 1, term = 1, i;
    for (i = PKA.length - 1; i >= 0; i--) { term *= Math.pow(10, PKA[i] - ph); sum += term; }
    return -Math.log(sum) / Math.LN10;
  }
  function X(k) { return X0 + (X1 - X0) * (k - LOW) / (TOP - LOW); }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function line(c, x, y, u, w) { return '<line class="' + c + '" x1="' + x.toFixed(2) + '" y1="' + y.toFixed(2) + '" x2="' + u.toFixed(2) + '" y2="' + w.toFixed(2) + '"/>'; }
  function text(c, x, y, s, side, hex) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '"' + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var pair = GLASS[v.glass - 1], a = loga(v.ph), k = pair.map(function (m) { return LOGK[m] + a; });
      var out = pair.map(function (m) { return v.mask && m === "Al" ? "masked" : v.ph >= SOLID[m] ? "solid" : ""; });
      var free = k.filter(function (x, i) { return !out[i]; }), best = free.length ? Math.max.apply(null, free) : -99;
      // The two rules of the chapter: the metal that answers has 8 or more, and the silent one is six units lower.
      var state = k.map(function (x, i) { return out[i] || (x >= 8 ? "answers" : best >= 8 && best - x < 6 ? "half" : "silent"); });
      var n = state.filter(function (s) { return s === "answers"; }).length;
      return { first: k[0], second: k[1], state: state, count: n,
        say: out[0] === "solid" ? "hydroxide" : n === 2 ? "both" : n === 0 ? "none" : state.indexOf("half") >= 0 ? "nearly" : "one" };
    },
    draw: function (v, m, t) {
      var l = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      for (k = -8; k <= 16; k += 4) out.push(line("grid", X(k), 34, X(k), 206), text("num", X(k), 220, String(k).replace("-", "\u2212")));
      out.push(line("axis", X0, 206, X1 + 4, 206), text("lab", X1, 240, "log K′", "end"), line("ref", X(8), 26, X(8), 206), text("num", X(8), 20, l ? "vạch 8" : "line of 8"));
      GLASS[v.glass - 1].forEach(function (name, i) {
        var y = 50 + 76 * i, x = i ? m.second : m.first, s = m.state[i], on = s === "answers", away = s === "solid" || s === "masked", a = Math.min(X(0), X(x));
        out.push(text("lab", 14, y + 16, ION[name], "start", INK[name]), text("lab", 14, y + 36, WORDS[s][l], "start"));
        out.push('<rect x="' + t.f2(a) + '" y="' + y + '" width="' + t.f2(Math.max(Math.abs(X(x) - X(0)), 1)) + '" height="34" stroke-width="2"' + (away ? ' stroke-dasharray="5 4"' : "") +
          ' fill-opacity="' + (on ? 0.6 : away ? 0 : 0.18) + '" style="' + ink("fill", INK[name]) + ";" + ink("stroke", INK[name]) + '"/>');
        out.push(line("axis", X(0), y - 6, X(0), y + 40));
      });
      return out.join("");
    },
  };
})());
