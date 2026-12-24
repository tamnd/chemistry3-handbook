/* F5, chapter 13: one line of a file with 6496 characters is changed, and the checksum of the whole file is computed again, with
   SHA-256 as its standard (FIPS 180-4) describes it. The file is readings.csv of the enzyme runs (Frère, Verlaine and Matagne 2023,
   CC BY 4.0, see data/P4/frere-enzyme). Only the digits behind "0." are kept here, since all the times go in steps of 3 s. The still
   twin is figs/F5/f5-13-sums.py. */
chbFigure("change-a-letter", (function () {
  var W = 440, H = 236, OLD = 2387, SAME = "#B45309", RUNS = [
    ["201", "05340602066707290791085109080964101810711120116912161260130313451385142514651503153415671598"],
    ["202", "0518057306280681073907950847089809460994104010871132117512181258129713341371140614401471"],
    ["203", "0526058406450704076008160871092509781027107611231170121612591301134213821420145714921526"],
    ["204", "0482054806090672073307910847090109541004105411031149119512411281132213611399143514701504"],
    ["205", "05640631069607600821088209380995104911001150119912461292133513771418145814951531156716011632"],
    ["401", "095510581162126313621457155116431734182219091993207721572235231123852457252625962662272727902851291029663022"],
    ["402", "0870097710821186128913901487158316771769185919472032211621982277235424282501257126392705"],
    ["403", "0970107311741273137014661560165217411829191519992081216022372313238724602530259726622727"],
    ["404", "0923103211371241134514451544164017351826191620042090217422562335241224862561263227002767"],
    ["601", "1140127314061537166717961921204521662285239825142626273628462954305831593260335834533547"],
    ["602", "1095122713601491161817451871199221122230234524602573268127892895299730993197329333883481"],
    ["603", "1204133514641592171918431964208522072324243825502660276728732978308131813279337534703561"],
    ["604", "124813831515164617751902202721512272239225102626274128532964307431813285338834903588368537803872"],
    ["801", "1859200821592309246026122761290730513192333134693604373738704002413242624390451846454770"],
    ["802", "2286243525842740289630313175331834623606374938934032417043074442457547064842496150875210"],
    ["1001", "272929083079325634313605377539474116428144464610477449335093525254125570572358726022"],
    ["1002", "2636281129843160333235033672384240074173434445084668483049865144530154505602575459056053"],
    ["1003", "26782859302931803334349736613820398141534290442145654714486250085154530154495594573958816022"]
  ];

  function file(digits) {
    var text = "run,time_s,absorbance\n";
    RUNS.forEach(function (r) {
      for (var k = 0; k < r[1].length / 4; k++) {
        var a = r[1].slice(4 * k, 4 * k + 4);
        if (r[0] === "403" && k === 16) a = String(digits);
        text += r[0] + "," + 3 * k + ".0,0." + a + "\n";
      }
    });
    return text;
  }

  // the constants of the standard: the first 32 bits behind the point of the square and cube roots of the first primes
  var K = [], START = [];
  for (var p = 2; K.length < 64; p++) {
    var prime = true;
    for (var d = 2; d * d <= p; d++) if (p % d === 0) prime = false;
    if (!prime) continue;
    if (START.length < 8) START.push(bits(p, 2));
    K.push(bits(p, 3));
  }
  // The root of p with 32 bits behind the point, in whole numbers, so that no rounding of the machine can change it.
  function bits(p, power) {
    var one = BigInt(1), low = BigInt(0), high = BigInt(p) << BigInt(32), goal = BigInt(p) << BigInt(32 * power);
    while (low < high) {
      var mid = (low + high + one) >> one;
      if ((power === 2 ? mid * mid : mid * mid * mid) <= goal) low = mid; else high = mid - one;
    }
    return Number(low & BigInt(0xffffffff)) | 0;
  }
  function turn(x, n) { return (x >>> n) | (x << (32 - n)); }

  function sha(text) {
    var n = text.length, size = ((n + 8) >> 6) + 1, w = [], h = START.slice(), i, j;
    for (i = 0; i < 16 * size; i++) w[i] = 0;
    for (i = 0; i < n; i++) w[i >> 2] |= text.charCodeAt(i) << (24 - 8 * (i % 4));
    w[n >> 2] |= 0x80 << (24 - 8 * (n % 4));
    w[16 * size - 1] = 8 * n;
    for (j = 0; j < size; j++) {
      var x = w.slice(16 * j, 16 * j + 16), s = h.slice();
      for (i = 0; i < 64; i++) {
        if (i > 15) {
          var a = x[i - 15], b = x[i - 2];
          x[i] = (x[i - 16] + (turn(a, 7) ^ turn(a, 18) ^ (a >>> 3)) + x[i - 7] + (turn(b, 17) ^ turn(b, 19) ^ (b >>> 10))) | 0;
        }
        var e = s[4], t1 = (s[7] + (turn(e, 6) ^ turn(e, 11) ^ turn(e, 25)) + ((e & s[5]) ^ (~e & s[6])) + K[i] + x[i]) | 0;
        var t2 = ((turn(s[0], 2) ^ turn(s[0], 13) ^ turn(s[0], 22)) + ((s[0] & s[1]) ^ (s[0] & s[2]) ^ (s[1] & s[2]))) | 0;
        s = [(t1 + t2) | 0, s[0], s[1], s[2], (s[3] + t1) | 0, s[4], s[5], s[6]];
      }
      h = h.map(function (q, k) { return (q + s[k]) | 0; });
    }
    return h.map(function (q) { return ("0000000" + (q >>> 0).toString(16)).slice(-8); }).join("");
  }

  var FIRST = sha(file(OLD));

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var now = sha(file(v.digits)), other = 0;
      for (var i = 0; i < 64; i++) if (now[i] !== FIRST[i]) other++;
      return { other: other, equal: 64 - other, now: now, say: other ? "changed" : "measured" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function words(x, y, s) { out.push('<text class="lab" x="' + x + '" y="' + y + '" text-anchor="start">' + s + "</text>"); }
      function code(x, y, s, size) {
        out.push('<text x="' + x + '" y="' + y + '" font-size="' + size + '" font-family="monospace" text-anchor="middle" fill="currentColor">' + s + "</text>");
      }
      [[OLD, FIRST, 24, vi ? "như đã đo" : "as it was measured"], [v.digits, m.now, 138, vi ? "số bạn chọn" : "as you set it"]].forEach(function (r) {
        words(28, r[2], (vi ? "dòng 179, " : "line 179, ") + r[3]);
        ("403,48.0,0." + r[0]).split("").forEach(function (ch, k) { code(236 + 11.5 * k, r[2], ch, 16); });
        for (var i = 0; i < 64; i++) {
          var x = 34 + 12 * (i % 32), y = r[2] + 30 + 30 * (i >> 5);
          if (FIRST[i] === m.now[i] && m.other) out.push('<rect x="' + (x - 5.6).toFixed(1) + '" y="' + (y - 15) + '" width="11.2" height="21" fill="' + SAME + '" fill-opacity="0.25" stroke="' + SAME +
            '" stroke-width="1.3"/>');
          code(x, y, r[1][i], 15);
        }
      });
      return out.join("");
    },
  };
})());
