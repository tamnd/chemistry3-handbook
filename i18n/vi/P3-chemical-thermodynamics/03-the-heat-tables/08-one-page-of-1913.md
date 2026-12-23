---
title: Một trang giấy năm 1913
source: content/P3-chemical-thermodynamics/03-the-heat-tables/08-one-page-of-1913.md
source_hash: c24feefa
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần bút chì, thước kẻ và máy tính bỏ túi. Các số đo lấy từ trang 247 của bài báo năm 1915 [@dickinson1915]. Một chương trình đã gõ chúng hai lần từ bản quét. Chưa có người nào so chúng với trang giấy hay làm thử bài này.

## Câu hỏi

Một viên benzoic acid ép chặt cháy trong bình thép. Nhiệt kế có 18 số đo. Một gam cho bao nhiêu nhiệt?

Trước khi bắt đầu, hãy viết ra một dự đoán. Phần hiệu chỉnh cho căn phòng bằng khoảng ______ phần trăm độ tăng.

::: lab lab:tab-dickinson (Nhiệt của benzoic acid, tính từ các số đo) {kind=data data=P3/dickinson-1915 materials=none}

**Những gì đã biết.** Mẫu nặng 1,4711 g. Nó được châm lửa lúc 1:52:47. Trong khoảng này, một ôm ứng với 10,069 K. Bình cùng với nước cần 3412,1 calo cho mỗi kelvin. Dây mồi và nitric acid cho 10,8 calo. Ở đây một calo là 4,181 J.

::: figure fig:tab-page {fig=p3-03-lab-dickinson-page width=1}
Các số đo: giờ trên đồng hồ và điện trở của dây platinum. Ba khối: trước, trong và sau khi cháy.
:::

**Việc của bạn.**

1. Tìm độ dốc của khối thứ nhất, tính bằng ôm mỗi giây. Lấy số đo đầu và số đo cuối của khối.
2. Tìm độ dốc của khối cuối. Lấy các số đo từ 1:56:15 trở đi. Chú ý đến dấu.
3. Mẫu cháy nhanh, nên $t_\mathrm{m}$ là 1:53:31. Kéo đường thứ nhất từ 1:52:28 tới $t_\mathrm{m}$.
4. Kéo đường cuối lùi từ 1:58:34 về $t_\mathrm{m}$.
5. Hiệu của hai số là độ thay đổi đã hiệu chỉnh, tính bằng ôm. Đổi nó ra kelvin.
6. Nhân với 3412,1, trừ đi 10,8, rồi chia cho khối lượng. Bạn được số calo cho một gam. Đổi nó ra kilôjun.

:::

## So sánh

- **Bước 1.** Từ 27,3308 đến 27,3345 trong 466 s: $\qty{7.94e-6}{ohm/s}$. Trang giấy ghi $\qty{7.88e-6}{ohm/s}$.
- **Bước 2.** Từ 27,6059 đến 27,6054 trong 565 s: $\qty{-8.8e-7}{ohm/s}$. Trang giấy ghi $\qty{-9.5e-7}{ohm/s}$. Ở đây bạn chỉ có một chữ số, nên đừng lo.
- **Bước 3 đến 5.** Điểm đầu là 27,3350 và điểm cuối là 27,6061, nên độ thay đổi là 0,2711 ôm hay 2,730 K. Trang giấy ghi 0,27109 ôm và 2,7296 K.
- **Bước 6.** $3412{,}1 \times 2{,}730 = 9315$, và $9315 - 10{,}8 = 9304$. Chia cho 1,4711 g, ta được 6325 calo, hay 26,44 kJ cho một gam. Trang giấy ghi 6323,8.

Phần hiệu chỉnh cho căn phòng lớn đến đâu? Không có hai đường thẳng, bạn được $27{,}6058 - 27{,}3345 = 0{,}2713$ ôm. Chỉ hơn 0,0002 ôm. Ở đây, đoạn lên chậm lúc trước và đoạn xuống chậm lúc sau gần như bù cho nhau. Ở @ex:tab-electric-1913 thì không, vì ở đó đường thứ nhất dốc gấp đôi và dài gấp ba.

Bây giờ hãy xem các sai số lớn đến đâu. Độ tăng lệch 0,0001 ôm là nhiệt lệch 0,04 phần trăm, tức 1,2 kJ cho một mol. Trong lần đo này ông đọc đến 0,0001 ôm. Giá trị trung bình của tất cả các lần đo có sai số 2 calo trong 6329, và ông mất hơn ba năm để đến được đó.

## Thay đổi một điều

- Trừ nhiệt của dây mồi nhưng quên nitric acid, tức là quên 5,8 trong 10,8 calo. Nhiệt của một gam thay đổi bao nhiêu?
- Dickinson cân trong không khí. Không khí nâng mọi vật lên một chút, và nâng vật nhẹ nhiều hơn vật nặng. Benzoic acid có 1,34 g/mL, các quả cân bằng đồng thau khoảng 8,4 g/mL, và không khí có 0,0012 g/mL. Khối lượng thật lớn hơn số trên cân bao nhiêu? Hãy hiệu chỉnh con số 26,44 kJ của ông rồi so với 26,433 kJ ở @ex:tab-benzoic-acid.

Đáp án: 3,9 calo, tức 0,06 phần trăm; và $0{,}0012 \times (1/1{,}34 - 1/8{,}4) = 0{,}00075$, nên nhiệt của một gam thật là 26,42 kJ. Số này thấp hơn giá trị năm 1942 0,05 phần trăm.
