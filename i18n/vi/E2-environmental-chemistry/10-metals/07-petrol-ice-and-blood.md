---
title: Xăng, băng và máu
source: content/E2-environmental-chemistry/10-metals/07-petrol-ice-and-blood.md
source_hash: 06c15cac
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các con số là thật. Các bước và đáp án do chúng tôi tính, và chưa ai làm trang này với một lớp học.

## Câu hỏi {#sec:hgm-petrol-lab}

Một nguồn bị đóng. Những nơi ở phía sau nó sạch lại nhanh đến đâu? Trong I1 bạn đã so máu của trẻ em với một đạo luật (@sec:sil-law-lab). Ở đây bạn so *ba* đường đi xuống với nhau, và băng mang đến một câu hỏi thứ hai mà máu không trả lời được: xăng có đúng là nguồn lớn đầu tiên không?

Hãy viết ba dự đoán trước khi bắt đầu. Thứ xuống nhanh nhất là (xăng, băng, máu). Băng có ngọn đồi chì đầu tiên vào quãng năm (1850, 1910, 1960). Từ 1970 đến 1992, chì trong băng xuống còn khoảng một phần (hai, mười, nghìn).

::: lab lab:hgm-petrol-and-blood (Ba thứ đi xuống) {kind=data data=greenland-lead,blood-lead}

**Số liệu.** Cả hai bộ nằm cạnh cuốn sách. Chúng tôi lấy trung bình năm năm từ các giá trị từng năm của băng, và chương trình làm việc ấy cũng nằm ở đó.

| Bộ số liệu | Nó chứa gì | Từ đâu | Giấy phép |
| --- | --- | --- | --- |
| `greenland-lead` | `lead-in-ice.csv`: 47 trung bình của chì trong một lõi băng, tính bằng ng/kg, từ 1772 đến 2002 | [@mcconnell2008; @greenlandice2008] | dùng tự do nếu có trích dẫn; điều khoản nằm cạnh số liệu |
| `blood-lead` | `children.csv`: 13 cuộc khảo sát trẻ em từ 1 đến 5 tuổi ở Hoa Kỳ, giá trị đứng giữa và giá trị của một phần hai mươi cao nhất, tính bằng µg/dL | [@epaace2026] | tài liệu của chính phủ Hoa Kỳ |

Đây là phần bạn cần. Với xăng có hai giá trị đã in: 200 000 tấn năm 1973 và 2000 tấn năm 1995 [@epa1996].

| Các năm của băng | Chì, ng/kg | | Các năm của máu | Giá trị giữa, µg/dL |
| --- | --: | --- | --- | --: |
| 1800 đến 1804 | 8,1 | | 1976 đến 1980 | 15 |
| 1850 đến 1854 | 13,8 | | 1988 đến 1991 | 3,5 |
| 1880 đến 1884 | 42,5 | | 1991 đến 1994 | 2,6 |
| 1890 đến 1894 | 115,8 | | 1999 đến 2000 | 2,2 |
| 1910 đến 1914 | 128,0 | | 2007 đến 2008 | 1,43 |
| 1930 đến 1934 | 42,9 | | 2017 đến 2020 | 0,6 |
| 1950 đến 1954 | 187,6 | | | |
| 1965 đến 1969 | 237,9 | | | |
| 1975 đến 1979 | 183,0 | | | |
| 1985 đến 1989 | 45,9 | | | |
| 1990 đến 1994 | 21,1 | | | |
| 1995 đến 1999 | 31,6 | | | |
| 2000 đến 2002 | 22,9 | | | |

**Làm gì.**

1. *Vẽ băng.* Đặt năm theo chiều ngang và chì theo chiều đứng, vẽ thành các chấm. Lấy điểm giữa của mỗi quãng năm. Bạn thấy mấy ngọn đồi?
2. *Ngọn đồi thứ nhất.* Xăng pha chì đến vào đầu những năm 1920. Những chấm nào không thể dính dáng đến nó? Những năm ấy người ta đốt gì?
3. *Đếm bằng số lần giảm một nửa.* Một con số đi từ $a$ xuống $b$ có $\log_2(a/b)$ lần giảm một nửa ở phía sau. Hãy tính nó cho xăng từ 1973 đến 1995. Làm như vậy cho băng, từ các năm 1965 đến 1969 tới các năm 1990 đến 1994. Rồi cho máu, từ cuộc khảo sát thứ nhất đến cuộc thứ ba.
4. *Thời gian cho một lần giảm một nửa.* Chia số năm cho số lần giảm một nửa, cho cả ba. Lấy điểm giữa của mỗi quãng.
5. *Xếp thứ tự.* Thứ nào xuống nhanh nhất, thứ nào chậm nhất? Hãy nêu một lí do cho máu và một lí do cho băng.
6. *Đoạn cuối của băng.* Hãy nhìn ba giá trị cuối. Băng có tiếp tục đi xuống không? So chúng với năm 1800.

:::

## Chúng tôi tìm thấy gì {#sec:hgm-petrol-answers}

- *Hai ngọn đồi.* Ngọn thứ nhất đứng từ 1890 đến 1919 với 66 đến 128 ng/kg, và ngọn thứ hai từ 1950 đến 1979 với tới 238. Giữa chúng là một thung lũng có 43.
- *Ngọn đồi thứ nhất là than.* Trước những năm 1920, xăng không có chì. Các tác giả tìm thấy dấu vết của than trong những lớp này [@mcconnell2008]. Vậy câu "trước khi có xăng thì không khí sạch" sai khoảng 60 năm.

| Thứ gì | Từ | Đến | Số lần giảm một nửa | Số năm | Số năm cho một lần |
| --- | --: | --: | --: | --: | --: |
| xăng, tấn | 200 000 | 2000 | 6,6 | 22 | 3,3 |
| máu, µg/dL | 15 | 2,6 | 2,5 | 14,5 | 5,7 |
| băng, ng/kg | 237,9 | 21,1 | 3,5 | 25 | 7,2 |

- *Thứ tự.* Xăng, rồi máu, rồi băng. Trong máu, chì cũ từ xương quay lại, và sơn cùng ống chì vẫn còn đó. Băng thì có một bầu trời rộng hơn ở trên: chì từ nhiều quốc gia rơi xuống nó, và các quốc gia ấy không dừng cùng một lúc.
- *Đoạn cuối.* Ba giá trị cuối là 21, 32 và 23. Trong những năm này băng không xuống nữa. Nó dừng ở hai đến bốn lần lượng của năm 1800. Phần còn lại do một thứ khác, không phải xăng, mang đến.

**Kết quả của bạn loại bỏ điều gì.** "Đóng nguồn là xong." Đóng một nguồn nhanh hơn nhiều so với làm cạn các kho chứa.

**Nó không nói điều gì.** Ba thứ cùng đi xuống không chứng minh rằng thứ này kéo thứ kia xuống. Cũng trong những năm ấy, chì rời khỏi mối hàn của đồ hộp và khỏi sơn, và các nhà máy có bộ lọc. Xăng chỉ có hai điểm, nên không ai thấy nó đi thế nào ở giữa. Và một lõi băng là một nơi. Vào một năm ít tuyết hoặc có hướng gió khác, nó có thể kể một câu chuyện khác, và vì thế chúng tôi lấy trung bình.

**Thay đổi một điều.** Bảng có 13 trong 47 trung bình của tệp. Hãy vẽ tất cả. Hai giá trị cạnh nhau khác nhau nhiều nhất là bao nhiêu? Bây giờ hãy chỉ giữ một trung bình trong mỗi 20 năm: 1800, 1820, 1840 và cứ thế. Bạn có còn thấy hai ngọn đồi không, và chúng cao bao nhiêu?
