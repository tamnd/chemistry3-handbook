---
title: Ba bản ghi của caffeine
source: content/A3-instrumental-analysis/10-mass-spectrometers/06-three-records-of-caffeine.md
source_hash: d6820cf0
translator: agent:vi-2026-12
reviewed_by: ""
---

Bài thực hành này làm trên giấy. Bạn chỉ cần ba danh sách con số, một bảng có bốn khối lượng và một máy tính bỏ túi. **Chưa có người nào làm thử.** Các kết quả ở cuối là từ phép tính của chính chúng tôi.

## Cái gì đã rời đi, và cặp nào tốt nhất? {#sec:msp-record-lab}

::: lab lab:msp-caffeine-record (Những phần caffeine mất đi) {kind=data data=three-spectra}

Bạn cần ba tệp trong `data/F5/three-spectra/extract`, hoặc @fig:msp-data-lab-record. Các tệp là bản ghi của MassBank, do Eawag đo bằng cách phun điện tích, và ai cũng dùng được miễn là ghi tên nguồn (CC BY) [@eawagcaffeine]. Mỗi tệp có phần đầu ghi các thông số cài đặt, và bên dưới là danh sách các pic. Hãy dành khoảng một giờ.

| Nguyên tử | C | H | N | O |
| --- | ---: | ---: | ---: | ---: |
| khối lượng chính xác tính bằng u | 12,000000 | 1,007825 | 14,003074 | 15,994915 |

1. **Dự đoán.** Cùng một ion bị đập vỡ bằng một cú đẩy nhẹ, một cú trung bình và một cú mạnh. Trong bản ghi nào 138 chiếm phần lớn nhất trong mọi ion?
2. **Đọc phần đầu.** Trong một tệp, hãy tìm nguồn, bộ phân tích, độ phân giải đã đặt và năng lượng va chạm. Mỗi dòng thuộc về hộp nào trong năm cái hộp?
3. **Các mất mát.** Trong bản ghi trung bình, hãy tính $195 \to 138$ và $138 \to 110$, và trong bản ghi mạnh, tính $138 \to 123$. Dùng mọi chữ số thập phân.
4. **Các nguyên tử.** Với bảng trên, hãy tìm công thức cho mỗi mất mát. Xét $\ce{C2H3NO}$, $\ce{C3H7N}$, $\ce{CO}$, $\ce{C2H4}$, $\ce{CH3}$ và $\ce{NH}$. Những công thức nào khớp trong phạm vi 0,001?
5. **Các phần.** Cộng mọi pic của mỗi bản ghi. 138 chiếm bao nhiêu phần, và 110 chiếm bao nhiêu phần?
6. **Lựa chọn.** Bạn được theo dõi hai cặp, và bạn muốn cả hai cặp đều mạnh. Bạn chọn năng lượng nào?
7. **Cái máy kia.** Một đồng nghiệp có máy ba bộ thanh tìm thấy các chiều cao khác khi đặt "60 phần trăm". Có ai trong hai người sai không?

:::

::: figure fig:msp-data-lab-record {fig=a3-10-data-lab-record width=1}
Tờ giấy của bài thực hành. Các pic lấy từ ba bản ghi; pic nào thấp hơn 1 phần trăm pic cao nhất thì được bỏ đi. Các chỗ trống dành cho bạn.
:::

## Chúng tôi đã tìm thấy gì {#sec:msp-record-results}

Đây là kết quả của chính chúng tôi. Hãy làm phần của bạn trước.

- *Phần đầu.* Bộ phận phun điện tích là nguồn. Bộ phân tích và con số 7500 đã đặt thuộc về bộ chọn. Năng lượng va chạm không thuộc về hai hộp này: nó nằm ở một hộp mẫu thứ hai, tức là buồng có chất khí.
- *Các mất mát.* 57,0215; 27,9950 và 15,0234.
- *Các nguyên tử.* $\ce{C2H3NO}$ có 57,0215, còn $\ce{C3H7N}$ có 57,0578, nhiều hơn mức cần 0,036. $\ce{CO}$ có 27,9949, còn $\ce{C2H4}$ có 28,0313. $\ce{CH3}$ có 15,0235, còn $\ce{NH}$ có 15,0109. Vậy ba mất mát là $\ce{C2H3NO}$, $\ce{CO}$ và $\ce{CH3}$.
- *Các phần.* 138 chiếm 4 phần trăm trong bản ghi nhẹ, 61 phần trăm trong bản ghi trung bình và 37 phần trăm trong bản ghi mạnh. 110 chiếm 0, 7 và 17 phần trăm.
- *Lựa chọn.* Nếu bạn chỉ cần cặp có 138, hãy lấy năng lượng trung bình. Nếu cả hai cặp phải mạnh thì một năng lượng ở giữa mức trung bình và mức mạnh là tốt hơn.
- *Cái máy kia.* Không ai sai cả. Một chất khí khác, một buồng dài khác và những điện trường khác cho ra những chiều cao khác khi đặt máy "giống nhau". Khối lượng của các mảnh thì ở đâu cũng như nhau. Vì thế có thể so *vị trí* của các vạch giữa các máy, còn *chiều cao* của chúng thì phải so thật cẩn thận.

**Điều mà số liệu không cho biết.** Trong mỗi bản ghi, vạch cao nhất được đặt bằng 999. Vì thế bạn không thấy được trong bản ghi nào có *nhiều* ion đến hơn. 61 phần trăm của một ít ion có thể ít hơn 37 phần trăm của rất nhiều ion. Muốn chọn năng lượng cho công việc thật, người ta so các số đếm của một máy trong cùng một ngày.

*Các con số tốt đến đâu?* Các khối lượng trong ba bản ghi khác nhau 0,0002, và các giá trị tính toán nằm ở giữa chúng. Với các chiều cao, bản ghi không cho sai số. Chúng tôi coi các phần tính ra là đúng trong vòng vài phần trăm, và việc chọn giữa 61 và 37 thì chắc chắn.
