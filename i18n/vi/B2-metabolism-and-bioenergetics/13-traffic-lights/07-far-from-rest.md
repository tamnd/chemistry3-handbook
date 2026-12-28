---
title: Xa chỗ nghỉ
source: content/B2-metabolism-and-bioenergetics/13-traffic-lights/07-far-from-rest.md
source_hash: 46e51172
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần một cái máy tính bỏ túi, hoặc một bảng tính trên máy vi tính, và khoảng 40 phút. Chưa có người nào làm bài này.

## Câu hỏi {#sec:trf-lab-question}

Có người đưa cho bạn lượng của mọi chất trong sự đường phân ở một hồng cầu, nhưng không nói enzyme nào là cổng. Chỉ từ các con số, bạn có tìm ra được những chỗ mà một cái cổng có thể đứng không?

::: lab lab:trf-far-from-rest (Mười bước trên cùng một thang) {kind=data data=B2/red-cell-steps materials=none}

Lượng các chất tính bằng mmol/L lấy từ một trang về sự đường phân [@wikipediaglycolysis2026]:

| Chất | mmol/L | Chất | mmol/L |
| --- | --- | --- | --- |
| glucose | 5,0 | 3-phosphoglycerate | 0,12 |
| glucose 6-phosphate | 0,083 | 2-phosphoglycerate | 0,03 |
| fructose 6-phosphate | 0,014 | phosphoenolpyruvate | 0,023 |
| fructose 1,6-bisphosphate | 0,031 | pyruvate | 0,051 |
| dihydroxyacetone phosphate | 0,14 | ATP | 1,85 |
| glyceraldehyde 3-phosphate | 0,019 | ADP | 0,14 |
| 1,3-bisphosphoglycerate | 0,001 | phosphate | 1,0 |

Với NAD⁺ và NADH, hãy lấy tỉ số 1000. Các giá trị chuẩn tính bằng kJ/mol cho bước 1 đến bước 10 là: −16,7; +1,67; −14,2; +23,9; +7,56; +6,30; −18,9; +4,4; +1,8; −31,7.

1. *Đoán trước.* Những bước nào ở xa chỗ nghỉ? Viết số của chúng ra.
2. Tính $K' = e^{-\Delta G^{\circ\prime}/RT}$ cho từng bước, với $RT = 2{,}579$ kJ/mol.
3. Tính $Q$ cho từng bước. Đổi các lượng ra mol/L. Việc này quan trọng với bước 4, nơi một phân tử thành hai, và với bước 6, bước nhận một phosphate. Không tính nước.
4. Tính $Q/K'$ và logarit cơ số mười của nó.
5. Đặt mười dấu chấm lên cái thang của @fig:trf-datalab-scale.
6. Đánh dấu mọi bước có $Q/K'$ thấp hơn 1/100.
:::

::: figure fig:trf-datalab-scale {fig=b2-13-data-ten-steps-from-rest width=1}
Cái thang cho bước 5. Mỗi vạch của lưới gấp mười lần vạch trước. Hãy chép lại, hoặc vẽ ngay vào sách.
:::

Để thử lại kết quả của việc số 4: bước 2 của sự đường phân có $Q/K'$ là 0,32, và bước 3 có 0,00068.

## Phân tích {#sec:trf-lab-analysis}

7. Trong các bước đã đánh dấu, con đường đi lên đi vòng qua những bước nào?
8. Vài bước có $Q/K'$ cao hơn 1. Vì sao điều này không thể đúng trong một tế bào mà sự đường phân đang chạy? Con số lớn nhất là bao nhiêu?
9. Có người nói: "Lượng glyceraldehyde 3-phosphate bị sai. Nó là 0,0074 chứ không phải 0,019." Điều này làm gì với bước 5 và bước 6?
10. Viết ba câu: cái thang cho thấy gì, bạn đã phải giả định gì, và cái thang không nói gì.

## Chúng tôi tìm thấy gì {#sec:trf-lab-found}

Hãy tự làm trước. Đây là kết quả của chúng tôi.

| Bước | $K'$ | $Q$ | $Q/K'$ | Logarit |
| --- | --- | --- | --- | --- |
| 1 | 650 | 0,0013 | $1{,}9 \times 10^{-6}$ | −5,7 |
| 2 | 0,52 | 0,17 | 0,32 | −0,5 |
| 3 | 246 | 0,17 | $6{,}8 \times 10^{-4}$ | −3,2 |
| 4 | $9{,}4 \times 10^{-5}$ | $8{,}6 \times 10^{-5}$ | 0,91 | 0,0 |
| 5 | 0,053 | 0,14 | 2,5 | +0,4 |
| 6 | 0,087 | 0,053 | 0,61 | −0,2 |
| 7 | 1520 | 1590 | 1,04 | 0,0 |
| 8 | 0,18 | 0,25 | 1,4 | +0,1 |
| 9 | 0,50 | 0,77 | 1,5 | +0,2 |
| 10 | $2{,}2 \times 10^{5}$ | 29 | $1{,}3 \times 10^{-4}$ | −3,9 |

*Các bước được đánh dấu* là 1, 3 và 10. Con đường đi lên đi vòng qua đúng ba bước này. Đó không phải là chuyện tình cờ. Một bước ở xa chỗ nghỉ thì không quay chiều được chỉ nhờ các lượng xê dịch một chút.

*Cao hơn 1* là các bước 5, 7, 8 và 9. Nếu đúng thế thì các bước này chạy ngược, và con đường bị đứt. Vậy trong bảng có thứ gì đó sai. Giá trị lớn nhất là của bước 5.

*Thay một con số mới thì không chữa được.* Với 0,0074 mmol/L, bước 5 thành 0,99, nhưng bước 6 lên đến 1,6. Hãy nhân $Q/K'$ của các bước 5 đến 9 với nhau. Các lượng ở giữa triệt tiêu, và còn lại 3,4. Vậy chỗ đáng nghi nằm ở các lượng tại hai đầu của đoạn này, ở ATP, ADP, phosphate hay tỉ số của NAD⁺, hoặc ở các hằng số. Một hệ số 3,4 là 3,2 kJ/mol. Với các lượng do nhiều phòng thí nghiệm đo, và với các hằng số cho 25 °C, sai số như thế không lớn.

*Cái thang không nói* bước nào trong ba bước giữ quyền kiểm soát. Muốn biết điều ấy, phải thay đổi một enzyme rồi nhìn thông lượng (@sec:trf-measured).
