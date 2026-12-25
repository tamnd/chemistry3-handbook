---
title: Cắt, đoán, đi vòng
source: content/T1-chemical-engineering-principles/11-the-whole-flow-sheet/02-cut-guess-go-round.md
source_hash: 311710d5
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đang ở trong phòng tắm của một khách sạn lạ. Phải vặn vòi bao nhiêu? Làm sao mà biết được. Thế là bạn vặn đại đến một chỗ, chờ, rồi thử nước. Sau đó bạn vặn lại, và lần này bạn không còn đoán mò nữa. Nước đã cho bạn biết một điều.

Bây giờ hãy làm y như thế với một sơ đồ dòng. Ta lấy vòng của Chương 5, vì ở đó bạn đã biết đích. Muốn tin một phương pháp thì trước hết nên thử nó ở chỗ đã biết đáp số.

## Hai con số ở cùng một chỗ {#sec:wfs-two-numbers}

::: figure fig:wfs-cut-and-guess {fig=t1-11-cut-and-guess width=1 interactive=wfs-go-round-by-hand}
Vòng được cắt ra ở dòng 7. Một đầu của chỗ cắt là số bạn đoán, đầu kia là số nhà máy trả lại. Trong hình động, bạn chọn số đoán đầu tiên rồi đi từng vòng một.
:::

Chỗ cắt có hai đầu (@fig:wfs-cut-and-guess). Ở đầu này, bạn viết số bạn *đoán*. Ở đầu kia là số mà nhà máy *trả lại* từ số đoán ấy. Trong ống thật chỉ có một dòng, nên hai số phải bằng nhau. Chừng nào chúng chưa bằng nhau thì bạn đoán còn sai. Nhưng con số vừa trả lại tốt hơn số bạn đoán, nên hãy mang nó sang đầu bên kia rồi đi thêm một vòng.

Quy tắc của nhà máy vẫn như trong @ex:rec-loop. Mỗi vòng có 100 mol khí mới đi vào: 99 mol chất phản ứng, tức là nitơ và hydrogen theo tỉ lệ một trên ba, và 1 mol argon. Một phần năm chất phản ứng thành ammonia, và ammonia được lấy ra hết. Trong phần khí còn lại, cứ 40 phần thì 1 phần rời khỏi nhà máy. Số còn lại quay về.

::: example ex:wfs-rounds (Từng vòng một, từ một vòng rỗng)
*Câu hỏi.* Bạn đoán rằng không có gì quay về. Nhà máy trả lại bao nhiêu, và cứ thế thì đi đến đâu?

*Vòng 1.* Số đoán: 0 mol chất phản ứng, 0 mol argon.

1. Trộn: $99 + 0 = 99$ mol chất phản ứng và $1 + 0 = 1$ mol argon.
2. Phản ứng: còn lại bốn phần năm, $0{,}8 \times 99 = 79{,}2$ mol. Argon vẫn là 1 mol.
3. Lấy ammonia ra: 19,8 mol đã mất đi tạo ra 9,9 mol ammonia.
4. Chia: 39 trong 40 phần quay về, $0{,}975 \times 79{,}2 = 77{,}2$ mol chất phản ứng và 0,975 mol argon.

Bạn đoán 0 và nhận lại 77,2. Khớp như thế thì quá kém, nhưng bắt đầu như thế thì tốt.

*Vòng 2.* Số đoán: 77,2 và 0,975 mol. Hỗn hợp có 176,2 và 1,975 mol. Làm lại đúng bốn bước ấy, bạn được 137,5 và 1,93 mol.

*Cứ thế tiếp tục.*

| Vòng | Chất phản ứng, số đoán, mol | Chất phản ứng quay về, mol | Argon quay về, mol | Ammonia, mol |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | 77,2 | 0,98 | 9,9 |
| 2 | 77,2 | 137,5 | 1,93 | 17,6 |
| 3 | 137,5 | 184,4 | 2,85 | 23,6 |
| 5 | 221,1 | 249,7 | 4,64 | 32,0 |
| 10 | 313,5 | 321,7 | 8,72 | 41,2 |
| 20 | 347,9 | 348,6 | 15,5 | 44,7 |
| 50 | 351,0 | 351,0 | 28,0 | 45,0 |
| 200 | 351,0 | 351,0 | 38,8 | 45,0 |

*Trả lời.* Chất phản ứng lặng ở 351 mol, và ammonia ở 45,0 mol. Đúng là kết quả mà chín bước tính ở Chương 5 đã cho. Argon phải đi đến 39 mol, và sau 200 vòng thì gần tới nơi.
:::

Hai trăm vòng bằng bút chì ư? Chẳng ai làm thế. Nếu có một trang tính, nó sẽ đi vòng thay bạn. Gõ `0` vào ô A1 và ô B1. Ở A2 gõ `=0.78*(99+A1)`, ở B2 gõ `=0.975*(1+B1)`. Chép hai ô ấy xuống 200 hàng. (Nếu trang tính của bạn viết số bằng dấu phẩy thì ở đây cũng dùng dấu phẩy.) Hệ số 0,78 là $0{,}8 \times 0{,}975$, tức là gộp bước 2 và bước 4 vào một.

Nhưng hãy nhìn lại chuyện vừa xảy ra. Bạn không hề biết đáp số, cũng không giải một phương trình nào, thế mà nhà máy tự dẫn bạn đến đích.

::: figure fig:wfs-reactants-round-by-round {fig=t1-11-reactants-round-by-round width=1}
Chất phản ứng trong dòng tuần hoàn qua 20 vòng đầu, bắt đầu từ vòng rỗng. Mỗi bậc đi lên lại nhỏ hơn bậc trước.
:::

Trong @fig:wfs-reactants-round-by-round, các bậc nhỏ dần. Bạn có thấy chúng nhỏ dần theo hệ số nào không? Bậc đầu là 77,2, bậc thứ hai là 60,2, bậc thứ ba là 47,0. Bậc nào cũng bằng 0,78 lần bậc trước. Ta sắp cần đến con số này.

## Việc bạn vừa làm có tên {#sec:wfs-name}

Hãy gộp bốn bước của một vòng vào một công thức. Nếu có $R$ mol chất phản ứng quay về, thì sau một vòng, số ấy thành

$$ g(R) = \qty{0.975}{} \times \qty{0.8}{} \times (99 + R) = \qty{0.78}{}\,(99 + R). $$

Đưa vào một số đoán thì được số đoán tiếp theo. Khi đến đích, con số không thay đổi nữa: đưa vào bao nhiêu thì ra bấy nhiêu.

::: definition def:wfs-iteration (Phép lặp điểm bất động) {lean="none: định nghĩa một phương pháp; phương pháp ấy cho kết quả gì thì xem các định lí tiếp theo"}
Một quy tắc $g$ biến một số cũ thành một số mới. Bắt đầu với số đoán $x_0$ rồi dùng quy tắc ấy hết lần này đến lần khác:

$$ x_{k+1} = g(x_k). $$

Đó là **phép lặp điểm bất động**. Số $x$ nào có $g(x) = x$ thì gọi là một *điểm bất động* của quy tắc.
:::

Ở đây $k$ đếm số vòng. Chữ *lặp* nghĩa là làm đi làm lại một việc. Điểm bất động là con số mà quy tắc để yên. Với vòng của ta, chỉ cần một dòng đại số là tìm ra: từ $R = 0{,}78\,(99 + R)$ suy ra $0{,}22\,R = 77{,}22$, vậy $R = 351$.

Một dòng đại số là xong thì đi vòng làm gì? Vì dòng ấy chỉ dùng được khi quy tắc đơn giản như ở đây. Nếu hộp này cần tra bảng hơi nước, hộp kia cần một đường cong đo trong phòng thí nghiệm, thì không ai xoay ngược quy tắc lại được. Nhưng dùng nó theo chiều xuôi thì vẫn được. Phương pháp này mạnh ở chỗ đó: nó chỉ đòi mỗi hộp làm việc mà hộp ấy làm được.

## Chất đến sau cùng {#sec:wfs-comes-last}

Bây giờ quay lại dự đoán của bạn ở đầu chương. Chất nào lặng sau cùng?

::: example ex:wfs-slow-one (Ai đến muộn, và vì sao)
*Câu hỏi.* Sau 20 vòng, chất phản ứng đã được 348,6 trong 351 mol, còn argon mới được 15,5 trong 39 mol. Vì sao argon chậm thế?

*Hãy nhìn phần còn thiếu,* đừng nhìn phần đã có. Lúc đầu thiếu 351 mol chất phản ứng. Sau một vòng còn thiếu $351 - 77{,}22 = 273{,}8$ mol, bằng 0,78 của 351. Sau hai vòng còn 0,78 của số ấy.

*Vì sao là 0,78?* Sai số đi qua nhà máy hệt như khí. Số đoán sai 1 mol thì 1 mol ấy vào thiết bị phản ứng, còn lại bốn phần năm, rồi 39 trong 40 phần của chỗ này quay về: $0{,}8 \times 0{,}975 = 0{,}78$.

*Argon* thì không phản ứng. Sai số của nó không mất đi chút nào trong thiết bị phản ứng, và ở chỗ chia chỉ 1 trong 40 phần rời đi. Vậy hệ số của mỗi vòng là 0,975. Sau 20 vòng vẫn còn $0{,}975^{20} = 0{,}60$ sai số, còn với chất phản ứng thì chỉ còn $0{,}78^{20} = 0{,}007$.

*Trả lời.* Hydrogen và nitơ lặng cùng một lúc, vì chúng được dùng theo đúng tỉ lệ lúc đi vào. Argon là chất sau cùng. Nó nhớ lâu nhất, vì chỉ có dòng nhỏ chảy ra ngoài mới giúp nó quên.
:::

::: figure fig:wfs-argon-is-the-slow-one {fig=t1-11-argon-is-the-slow-one width=1}
Chất phản ứng và argon qua 200 vòng, tính bằng phần của giá trị cuối. Một bên đã đến từ lâu, bên kia vẫn còn trên đường.
:::

Bạn có đoán đúng không? Nếu bạn nói "hydrogen, vì nó nhiều nhất", hãy nhìn lại @fig:wfs-argon-is-the-slow-one. Có *nhiều* hay ít không quan trọng. Quan trọng là bao nhiêu phần của sai số quay về.

Trong phòng tắm khách sạn cũng thế, với cái ống dài trong tường. Vòi vặn là được ngay, nước thì đến muộn, và ai không kiên nhẫn sẽ vặn quá tay.

## Bắt đầu từ đâu cũng được {#sec:wfs-any-start}

Nhưng nếu số đoán đầu tiên rất tệ thì sao? Ta hãy thử làm cho phương pháp này hỏng xem.

::: figure fig:wfs-three-guesses-one-end {fig=t1-11-three-guesses-one-end width=1}
Ba cách bắt đầu: một vòng rỗng, một vòng chứa quá nhiều, và một vòng gần đúng sẵn. Cả ba kết thúc ở cùng một độ cao.
:::

Trong @fig:wfs-three-guesses-one-end, một người bắt đầu từ số không, một người bắt đầu với 900 mol, trong đó có 100 mol argon. Người thứ ba đã đọc Chương 5 nên bắt đầu với 380 mol, trong đó có 40 mol argon. Sau 5 vòng, họ ở 254, 573 và 388 mol. Cuối cùng cả ba đều ở 390 mol.

Đích không nhớ ai bắt đầu ở đâu. Mỗi vòng xoá 22 phần trăm sai số của chất phản ứng và 2,5 phần trăm sai số của argon, và chẳng hỏi sai số ấy từ đâu ra. Vậy số đoán đầu tiên chỉ quyết định bạn phải đi vòng *bao lâu*. Bạn cứ tự do chọn, không việc gì phải ngại.

Hãy nhìn lại hai chỗ bắt đầu ở xa. Sau 20 vòng, một bên vẫn thấp hơn 26 mol, bên kia vẫn cao hơn 40 mol. Từ đó họ nhích đi rất chậm. Vì sao? Phần sai số còn lại hầu như toàn là argon.

## Một vòng không phải là một ngày {#sec:wfs-not-a-day}

Bạn đã thấy những con số kiểu này rồi. Ở @sec:rec-three-rounds, người ta mở máy, và khí đi vòng thứ nhất, vòng thứ hai rồi vòng thứ ba. Bảng ở đó giống hệt bảng trên đây. Vậy một vòng của bút chì có phải là một vòng của khí không?

::: figure fig:wfs-rounds-as-days {fig=t1-11-rounds-as-days width=1}
Một vòng bằng bút chì, và một vòng của khí sau khi mở máy. Nếu bắt đầu từ vòng rỗng thì các con số giống nhau. Với mọi số đoán khác, chỉ có đích là giống nhau.
:::

Chỉ phải khi bạn bắt đầu từ vòng rỗng, và khi hộp nào cũng đáp lại ngay lập tức (@fig:wfs-rounds-as-days). Chẳng nhà máy nào khởi động với 900 mol từ trên trời rơi xuống. Các vòng này là đường đi trong *cuốn vở* của bạn. Nhà máy có đường đi riêng của nó, với những bể phải đầy dần và những khối thép phải ấm dần, và bạn học cách theo dõi đường ấy ở Chương 10. Hai đường chỉ chung nhau cái đích, vì đến đích thì không có gì thay đổi nữa.

## Khi chưa có máy tính {#sec:wfs-before-machines}

::: figure fig:wfs-history-first-flow-sheets {fig=t1-11-history-first-flow-sheets width=1}
Từ thước tính đến chương trình. Phương pháp vẫn như cũ. Chỉ có bàn tay đi vòng là khác.
:::

Khi chưa có máy tính, người ta làm thế nào? Họ làm đúng việc bạn làm trong chương này. Ba người dạy môn này đã kể lại chuyện hồi ấy. Người ta tính bằng tay, với thước tính hoặc máy tính cơ. Có dòng tuần hoàn thì công việc có thể hết sức chậm và chán, và đôi khi một phép cân bằng chưa thật khớp cũng được cho qua [@biegler1996].

Giữa những năm 1950 có máy tính IBM 704 và ngôn ngữ FORTRAN. Đến năm 1967, ít nhất sáu chương trình của các công ty và hai chương trình của các trường đại học đã tính được một sơ đồ dòng. Một chương trình năm 1968 đòi người dùng một thứ mà giờ bạn đã biết: một số đoán cho một dòng trong mỗi vòng. Rồi nó đi vòng cho đến khi thay đổi đủ nhỏ [@biegler1996]. Công ty Monsanto đã viết một chương trình cho các nhà máy của mình. Từ năm 1968, họ cấp phép cho người khác dùng, và đến giữa những năm 1970 đã có hơn bảy mươi công ty sử dụng [@scihistflowtran2026].

Các chương trình ngày nay làm được nhiều hơn hẳn. Nhưng khi một chương trình hiện ra chữ "iteration" cùng một con số cứ tăng dần, bạn biết nó đang làm gì trong đó. Nó đang đi vòng.

::: figure fig:wfs-check-which-end {fig=t1-11-check-which-end width=1}
Câu hỏi tự kiểm tra. Năm vòng của một vòng tuần hoàn khác. Đường này sẽ dừng ở đâu?
:::

::: check chk:wfs-rounds
1. Trả lời câu hỏi của @fig:wfs-check-which-end. Trước hết hãy nhìn các bậc.
2. Đi một vòng từ số đoán 351 mol chất phản ứng và 0 mol argon. Bao nhiêu quay về? Điều đó cho bạn biết gì về hai cột của bảng?
3. Ở vòng 7, có người gõ nhầm 25 thay vì 250. Đích sẽ ra sao?
4. Một vòng không có dòng xả, và mỗi vòng có 1 mol argon đi vào. Phép lặp cho argon có đi đến đích không?
:::
