---
title: Định luật Fick
source: content/T2-transport-phenomena-and-unit-operations/04-ficks-law/index.md
source_hash: 282a483c
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:mfx-opening-two-drops {fig=t2-04-opening-two-drops width=1}
Hai giọt nước treo trên một chiếc lá, giọt này rộng gấp đôi giọt kia. Có năm hình, cạnh mỗi hình là một chiếc đồng hồ. Khi giọt nhỏ biến mất, giọt lớn mới mất một phần tư bề mặt. Các kích thước được tính cho không khí 20 °C, đang chứa một nửa lượng hơi ẩm mà nó có thể chứa.
:::

Lúc mặt trời mọc, một giọt nước treo trên chiếc lá. Trong không khí khô, nó sống được bao lâu?

Bạn có thể ngồi xem. Bên cạnh nó là giọt thứ hai, chỉ rộng bằng một nửa. Sau nửa giờ, giọt nhỏ không còn, còn giọt lớn trông gần như lúc đầu (@fig:mfx-opening-two-drops). Rồi giọt lớn cũng co lại, đầu tiên thì chậm, đến cuối thì nhanh. Phần mười milimét cuối cùng biến mất trong chưa đầy nửa phút. Không ai chạm vào lá, và trời không có gió.

Cái gì giữ nước lại lâu đến thế? Ở Chương 1 bạn đã thấy phân tử nước bay hàng trăm mét trong một giây. Lúc nào cũng có phân tử rời bề mặt giọt nước. Nếu phân tử nào cũng thoát được thì giọt nước đã hết trong chớp mắt.

::: figure fig:mfx-three-views-evaporation {fig=t2-04-three-views-evaporation width=1}
Cùng một giọt nước nhìn theo ba cách: điều bạn thấy, điều các phân tử làm, và điều đường cong của hơi nước nói. Các phân tử được mô phỏng với một hạt giống cố định.
:::

Phần lớn không thoát được. Chúng bay một đoạn rất ngắn, va vào không khí, đổi hướng rồi trở về nước (@fig:mfx-three-views-evaporation). Vậy giọt nước mặc một chiếc áo bằng chính hơi của mình. Chỉ những gì đi *xuyên qua chiếc áo này* mới mất đi. Chương này tính chiếc áo ấy. Rồi chúng ta làm như thế cho một cốc nước, cho một chất khí đi vào ao, và cho một chiếc lá đang thở.

::: figure fig:mfx-look-here-first {fig=t2-04-look-here-first width=1}
Hãy nhìn vào đây trước. Một lớp trong đó không có gì chảy, một phía ướt, một phía khô, và một mũi tên. Gần như mọi thứ trong chương này là hình ấy, uốn thành hình dạng khác.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- viết định luật Fick với hai phần, một phần được mang đi và một phần tự đi;
- tính xem một cốc nước mất bao nhiêu trong một ngày, và một giọt nước sống bao lâu;
- nói khi nào thì dạng ngắn của định luật là đủ tốt;
- vẽ đường phân bố qua mặt phân cách của hai pha, với bước nhảy ở đúng chỗ;
- đặt một trở lực ở mỗi phía của mặt phân cách và nói phía nào giữ lại.

## Bạn đã sẵn sàng chưa?

1. Mỗi giây, một lát không khí nhận 5 phân tử từ bên trái và đưa 3 phân tử sang bên phải. Điều gì xảy ra trong lát ấy?
2. Không khí 20 °C chứa được hơi nước đến áp suất 2,34 kPa. Độ ẩm tương đối là 50 phần trăm. Áp suất của hơi nước là bao nhiêu?
3. $1/r$ bằng bao nhiêu khi $r$ = 1, 2 và 4, và giữa hai giá trị nào nó giảm nhanh hơn?

Đây là câu trả lời. Ở câu 1, mỗi giây có thêm hai phân tử ở lại, và nồng độ tăng. Ở câu 2 là 1,17 kPa. Ở câu 3, các giá trị là 1; 0,5 và 0,25, và nó giảm nhanh hơn ở giữa 1 và 2. Nếu hai trong ba câu bạn trả lời được ngay, hãy đi tiếp. Nếu không, hãy đọc các khung sau.

> **Lát mỏng và chiếc đồng hồ.** Cái gì vào một lát mỏng mà không ra thì ở lại bên trong. Đó là @eq:stw-slice. Nếu mật độ dòng vào bằng mật độ dòng ra thì đường phân bố giữ nguyên. Để đi qua khoảng cách $L$, đám phân tử cần khoảng thời gian $L^2/2D$ (@sec:stw-clock).

> **Không khí ẩm.** Trên mặt nước, hơi nước có một áp suất chỉ phụ thuộc vào nhiệt độ. Độ ẩm tương đối cho biết không khí có được bao nhiêu phần của áp suất ấy (@def:vap-relative-humidity). Áp suất $p$ của một khí cũng là nồng độ $p/RT$. Với nước ở 20 °C, giá trị lớn nhất là $2339/(8{,}314\times293{,}15) = 0{,}960$ mol/m³.

> **Khí trong nước.** Khí tan vào nước cho đến khi hai bên cân bằng với nhau. Áp suất trên mặt nước gấp đôi thì lượng khí trong nước gấp đôi. Đó là định luật Henry (@law:mix-henry).

## Chương này đứng ở đâu

Chương 1 đếm những người đi và tìm ra định luật Fick cho một hỗn hợp loãng đứng yên. Định luật Newton (@law:vsc-newton) cùng một kiểu như thế cho động lượng, và định luật Fourier (@law:cdc-fourier) cho nhiệt. Ở đây các phân tử trở lại, và chúng làm hai việc mà nhiệt không làm được. Chúng chính là chất khí, nên khi đi, chúng có thể làm cả khối khí chuyển động. Và ở mặt phân cách của hai pha, nồng độ của chúng có bước nhảy. Sau đó Chương 5 hỏi lớp không khí đứng yên dày bao nhiêu, khi chẳng ai dựng nó lên.

## Dự đoán

Hai cốc nước giống hệt nhau đứng cạnh nhau trong một phòng yên tĩnh. Ở cốc thứ nhất, mặt nước thấp hơn miệng cốc 1 cm, ở cốc thứ hai là 5 cm. Trong một ngày, cốc thứ nhất mất gấp mấy lần cốc thứ hai?

- như nhau
- gấp hai lần
- gấp năm lần
- gấp hai mươi lăm lần

Hãy ghi một câu trả lời và một lí do. Lời giải ở @sec:mfx-two-levels.
