---
title: Răng và phần ba
source: content/B2-metabolism-and-bioenergetics/11-mitchell-and-the-turning-enzyme/04-teeth-and-thirds.md
source_hash: c7be9981
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một bộ bánh răng không khớp {#sec:mtc-teeth}

Cái vành có tám răng, và cái đầu có ba túi. Trọn một vòng nhận tám H⁺ và làm ra ba ATP. Vậy một ATP tốn

$$ \frac{\ce{H+}}{\text{ATP}} = \frac{N_\mathrm{c}}{3} $$ {#eq:mtc-teeth}

tính ở cái vành, với $N_\mathrm{c}$ là số răng. Với tám răng, đó là $8/3 = 2{,}67$. Lời đoán của bạn ở đầu chương có đúng không?

Chẳng có H⁺ nào bị cắt ra từng mảnh. Các ATP không tốn bằng nhau. Hãy quay cái vành từng răng một, và xem khi nào đủ một phần ba vòng: sau 3 răng, sau 6 răng, và sau 8 răng. Vậy ba ATP tốn ba, ba và hai H⁺, và trung bình là 2,67 (@fig:mtc-teeth). Trong hoá học, một số lẻ gần như lúc nào cũng có nghĩa này: có người đã lấy trung bình.

::: figure fig:mtc-teeth {fig=b2-11-teeth-against-thirds width=1 interactive=teeth-against-thirds}
Các vành có 8, 10 và 14 răng, đặt trên cùng ba phần ba. Trên trang web, bạn dời một cái vành từng răng một, và phép đếm chạy theo.
:::

Nhưng làm sao cái trục đứng yên được ở giữa răng 2 và răng 3, chỗ mà chưa túi nào sẵn sàng? Nó không cần đứng yên. Cái trục và tay giữ không cứng. Trong các bức hình của cỗ máy, người ta thấy chúng xoắn và cong [@zhou2015]. Vì thế bánh xe có thể đi tiếp một răng, còn cái đầu thì chờ và để cái trục xoắn lại một chút. *Đó là cái lò xo mà chúng ta đi tìm.* Ba H⁺ không cần gặp nhau. Chúng đến lần lượt từng hạt, và cái trục giữ lấy cái tổng.

Số răng không giống nhau ở mọi sinh vật. Bò có tám răng, và có lẽ mọi loài vật có xương sống đều thế. Nấm, vi khuẩn và lá cây có từ mười đến mười lăm [@watt2010]. Trong các bọng màu lục của lá có 14 [@yokoyama2023].

## Như thế có đủ không? {#sec:mtc-is-it-enough}

::: example ex:mtc-is-it-enough (Tám răng có trả nổi ba ATP không?)
Một mol H⁺ đáng giá 17,4 kJ. Trong nước của tế bào, một mol ATP tốn khoảng 50 kJ. Một cái vành tám răng có trả nổi không?

*Lời giải.* $17{,}4 \times 8/3 = 46$ kJ cho một mol ATP. Số ấy *không* đủ cho 48, và càng không đủ cho 55.

*Sai ở đâu?* Phép tính thì đúng. Nhưng ATP của cái vành chưa ở chỗ mà ta cần. Nó ở *bên trong* ti thể, và ở đó nó rẻ hơn. Một bài viết tổng quát tính với 40 kJ/mol ở bên trong [@wikipediachemiosmosis2026]. Với 40 thì bánh xe đủ khoẻ. Đưa ATP ra ngoài thì phải trả thêm.

*Kiểm tra.* 46 lớn hơn 40 và nhỏ hơn 50. Vậy bánh xe quay được, và phải có ai khác nâng ATP qua bức tường.
:::

::: figure fig:mtc-carrier {fig=b2-11-carrier-takes-one width=1}
Hai cánh cửa trong tường. Một cánh đưa ADP vào và ATP ra, cánh kia đưa phosphate vào cùng với một H⁺. Cả hai cộng lại tốn một H⁺ và một điện tích.
:::

Ai nâng nó? Trong bức tường trong có hai cánh cửa (@fig:mtc-carrier).

- Một cánh cửa làm việc đổi chác: một ADP đi vào, một ATP đi ra [@wikipediatranslocator2026]. Ở đây ADP có ba điện tích âm, và ATP có bốn. Vậy tính gộp lại, một điện tích âm đi ra. Bên trong mang điện âm, nên nó rất vui được đẩy điện tích ấy ra. Việc này tốn một điện tích của điện áp.
- Cánh cửa kia cho một phosphate vào cùng với một H⁺. Hai điện tích bù nhau. Việc này làm *đám đông* mất một H⁺, và điện áp không mất gì.

Bây giờ hãy cộng hai việc lại. Một điện tích lấy từ điện áp, một H⁺ lấy từ đám đông. Đó đúng là cái mà *một H⁺* trả khi nó tự đi vào. Vậy mỗi ATP ra đến tế bào tốn hơn một H⁺ so với ở cái vành:

$$ \frac{8}{3} + 1 = \frac{11}{3} = \qty{3.67}{} . $$

Và $17{,}4 \times 11/3 = 64$ kJ/mol. Số ấy đủ cho 48, cho 50 và cho 55.

## Một cái khay đáng giá bao nhiêu {#sec:mtc-tray}

::: definition def:mtc-p-o (Tỉ số P/O) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Tỉ số P/O** là số ATP được làm ra từ ADP và phosphate trong khi một *nguyên tử* oxygen trở thành nước. Một nguyên tử oxygen nhận hai electron. Vì vậy đó cũng là số ATP cho một khay, NADH hoặc $\ce{QH2}$.
:::

Bây giờ bạn tính được nó. NADH đưa mười H⁺ ra ngoài, và một ATP tốn 3,67. Với $\ce{QH2}$ thì là sáu.

| Vành | H⁺ cho một ATP trong tế bào | ATP cho NADH | ATP cho $\ce{QH2}$ |
| --- | ---: | ---: | ---: |
| 8 răng | 3,67 | $10/3{,}67 = 2{,}73$ | $6/3{,}67 = 1{,}64$ |
| 10 răng | 4,33 | 2,31 | 1,38 |

Đây là các *giới hạn*. Chúng đúng khi không một H⁺ nào về bằng lối khác. Vậy người ta đo được gì? Người ta đo tỉ số này từ năm 1937. Một bài tổng quan năm 2005 thấy rằng khoảng 2,5 và 1,5 hợp với phần lớn các báo cáo, và nói thêm rằng 2,3 và 1,4 cũng có thể đúng [@hinkle2005]. Hai giá trị 2,5 và 1,5 là cái bạn thu được khi một ATP tốn bốn H⁺. Phần lớn sách dùng chúng.

## Cuốn sổ của một glucose {#sec:mtc-ledger}

Đây là cột mốc. Sổ sách của Chương 5, 7 và 10 gặp nhau trên một trang. Nhưng trước hết, hai trong số các khay phải vào được bên trong.

Sự đường phân làm đầy hai NADH trong nước của tế bào. Chuỗi chỉ nhận NADH từ *bên trong*, và NADH không qua được bức tường trong [@wikipediamalateshuttle2026]. Vậy cái đi qua không phải là cái khay mà là hai electron nằm trên khay. Có hai cách (@fig:mtc-shuttles).

::: figure fig:mtc-shuttles {fig=b2-11-two-shuttles width=1}
Các electron từ bên ngoài vào thế nào. Cách bên trái làm đầy một NADH ở bên trong, cách bên phải làm đầy Q trong tường.
:::

- *Malate chở chúng.* Ở bên ngoài, oxaloacetate nhận các electron và thành malate. Malate đi vào. Ở bên trong, nó trao các electron cho NAD⁺. Cái khay bên ngoài có giá trị như một cái khay bên trong.
- *Glycerol 3-phosphate chở chúng.* Nó trao chúng cho một flavin trong tường, và flavin trao cho Q [@wikipediaglycerolshuttle2026]. Cách này ngắn, nhưng cặp electron bỏ qua Phức hệ I. Cặp ấy nâng sáu H⁺ chứ không phải mười.

::: example ex:mtc-ledger (Cuốn sổ của một glucose)
Một glucose thành sáu $\ce{CO2}$. Nó cho nhiều nhất bao nhiêu ATP, với một cái vành tám răng?

*Lời giải.* Hãy đếm các khay, rồi H⁺, rồi ATP.

| Ở đâu | Làm ra trực tiếp | Khay | H⁺ |
| --- | ---: | --- | ---: |
| sự đường phân | 2 ATP | 2 NADH, bên ngoài | $2 \times 10$ |
| pyruvate thành acetyl-CoA | | 2 NADH | $2 \times 10$ |
| chu trình citric acid, hai vòng | 2 GTP | 6 NADH | $6 \times 10$ |
| | | 2 $\ce{FADH2}$ | $2 \times 6$ |
| tổng | 4 | 12 khay | 112 |

112 H⁺, với 3,67 cho mỗi ATP, làm ra 30,5 ATP. Thêm bốn từ cột thứ hai là **34,5**. Nếu hai khay bên ngoài đi theo cách glycerol 3-phosphate, chúng nâng 12 H⁺ chứ không phải 20. Khi ấy là 104 H⁺, và **32,4** ATP.

*Kiểm tra.* Hãy tính theo khay: $10 \times 2{,}727 + 2 \times 1{,}636 + 4 = 34{,}5$. Và các electron phải khớp với không khí: 12 khay mang đến 24 electron, và $\ce{6 O2}$ nhận 24.
:::

::: figure fig:mtc-ledger {fig=b2-11-ledger-of-one-glucose width=1}
Bốn trang sổ của một glucose: khay, H⁺, ATP, và cuối cùng là khoảng giá trị.
:::

Với các tỉ số đo được thì là $10 \times 2{,}5 + 2 \times 1{,}5 + 4 = 32$, hoặc 30 với cách ngắn hơn. Đó là con số 30 của Chương 6.

Và còn những hoá đơn nhỏ hơn mà chúng tôi đã bỏ qua. Hai GTP được làm ra ở bên trong, và đưa chúng ra ngoài dưới dạng ATP thì tốn một H⁺ cho mỗi cái. Cách đi nhờ malate, theo phép đếm của chính chúng tôi, lấy một H⁺ cho mỗi khay, vì có một điện tích đi cùng. Tính cả hai, 112 còn 108, và giới hạn giảm từ 34,5 xuống 33,5. Với cách ngắn hơn thì là 31,8.

## Số 38 từ đâu ra? {#sec:mtc-why-38}

Nhiều cuốn sách, cái cốc và tấm áp phích ghi 38. Chưa ai đo được con số ấy. Nó đến từ một thời mà người ta cho mỗi khay một số ATP *nguyên*: ba cho NADH, hai cho $\ce{FADH2}$. Khi ấy là $10 \times 3 + 2 \times 2 + 4 = 38$. Con số này già hơn phép đếm proton [@wikipediamalateshuttle2026].

::: figure fig:mtc-why-38 {fig=b2-11-why-38 width=1}
Năm con số cho cùng một glucose, và cái gì làm cho mỗi con số nhỏ hơn con số trước.
:::

Trong một thế giới có X, điều ấy đúng. Một phân tử trao một phosphate, và không có nửa phosphate. Với một bức tường và một đám đông thì lí do ấy không còn. Một cái khay trả tiền vào một cái ví chung, và 2,73 là một cái giá như mọi cái giá khác.

Vậy con số đúng là bao nhiêu? *Khoảng 30, và nó không cố định.* Nó tuỳ vào cách đi của các khay bên ngoài, tuỳ vào những việc khác ngoài ATP mà tế bào dùng đám đông để làm, và tuỳ vào chỗ rò lớn chừng nào. Hãy cẩn thận với bất cứ ai nói với bạn con số này với một chữ số thập phân mà không có khoảng giá trị. Kể cả chúng tôi.

Vậy cỗ máy này tốt chừng nào? Glucose cháy với năng lượng Gibbs 2883 kJ/mol. Ba mươi hai ATP, mỗi mol 50 kJ, giữ được 1600 kJ/mol, và đó là 56 phần trăm. Phần còn lại không làm ra công nữa. Có bao nhiêu *nhiệt* đi ra lại là một câu hỏi khác, và nó trở lại ở @mis:mtc-makes-energy. Đừng tin con số 56 nhiều quá. 2883 là một giá trị chuẩn, còn 50 thuộc về một tế bào.

::: check chk:mtc-ledger
@fig:mtc-check-ledger có cuốn sổ của *một pyruvate* cháy thành $\ce{CO2}$ ở bên trong một ti thể, với ba chỗ trống. Hãy lấy tám răng.

1. Các khay của nó nâng bao nhiêu H⁺?
2. Ở mức giới hạn, đó là bao nhiêu ATP, tính cả GTP?
3. Một glucose cho hai pyruvate. Còn lại bao nhiêu cho sự đường phân với hai khay bên ngoài, nếu chúng đi nhờ malate?
:::

::: figure fig:mtc-check-ledger {fig=b2-11-check-ledger width=1}
Dành cho @chk:mtc-ledger.
:::
