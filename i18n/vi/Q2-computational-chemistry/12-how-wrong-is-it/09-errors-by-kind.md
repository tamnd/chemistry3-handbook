---
title: Sai số theo loại
source: content/Q2-computational-chemistry/12-how-wrong-is-it/09-errors-by-kind.md
source_hash: "83f9fac2"
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành với số liệu có sẵn.** Bạn cần giấy kẻ ô và một máy tính bỏ túi. Nó mất khoảng một giờ.

## Câu hỏi

Một chương trình sai trung bình khoảng 3 kJ/mol. Bạn có làm nó tốt hơn được không khi không đụng vào nó, và làm sao biết một cách trung thực là bạn đã làm được?

::: lab lab:err-errors-by-kind (Sửa một chương trình bằng bút chì) {kind=data data=hydration-kinds}

Đây là 24 phân tử của bảng, mỗi loại bốn phân tử. Các con số là năng lượng Gibbs cho bước đi từ pha khí vào $\ce{H2O}$, tính bằng kJ/mol, đo được và tính được.

| Loại | Phân tử | Đo được | Tính được |
| --- | --- | ---: | ---: |
| alkane | ethane | 7,7 | 10,3 |
| | butane | 8,8 | 10,8 |
| | hexane | 10,4 | 11,9 |
| | octane | 12,0 | 12,9 |
| alkene | propene | 5,5 | 9,7 |
| | but-1-ene | 5,8 | 9,9 |
| | hex-1-ene | 6,6 | 11,0 |
| | oct-1-ene | 8,0 | 12,1 |
| benzene mang mạch nhánh | toluene | −3,8 | −3,3 |
| | ethylbenzene | −3,3 | −2,6 |
| | butylbenzene | −1,7 | −1,0 |
| | pentylbenzene | −1,0 | −0,4 |
| alcohol | ethanol | −20,9 | −14,2 |
| | propan-1-ol | −20,3 | −13,9 |
| | butan-1-ol | −19,7 | −13,5 |
| | hexan-1-ol | −18,4 | −12,6 |
| ketone | acetone | −15,9 | −14,7 |
| | pentan-2-one | −14,7 | −13,3 |
| | hexan-2-one | −13,7 | −12,6 |
| | heptan-2-one | −12,7 | −12,3 |
| ester | methyl formate | −11,6 | −16,9 |
| | methyl acetate | −13,1 | −16,0 |
| | ethyl acetate | −12,3 | −15,7 |
| | ethyl propanoate | −11,2 | −13,5 |

Và đây là mười hai phân tử nữa, để thử. *Đừng dùng chúng trước quy tắc 6.*

| Phân tử | Đo được | Tính được | Phân tử | Đo được | Tính được |
| --- | ---: | ---: | --- | ---: | ---: |
| methane | 8,4 | 10,3 | methanol | −21,3 | −14,6 |
| decane | 13,2 | 13,9 | octan-1-ol | −17,1 | −11,3 |
| pent-1-ene | 7,0 | 10,6 | octan-2-one | −12,0 | −11,5 |
| hept-1-ene | 6,9 | 11,5 | nonan-2-one | −10,4 | −10,7 |
| propylbenzene | −2,2 | −2,1 | propyl acetate | −11,7 | −14,6 |
| hexylbenzene | −0,2 | −0,4 | methyl hexanoate | −10,4 | −13,8 |

**Việc của bạn.**

1. **Đoán.** Chương trình đối xử với loại nào tệ nhất? Hãy viết ra.
2. *Tính* 24 sai số, lấy số tính được trừ số đo được.
3. *Vẽ* chúng thành các điểm, mỗi loại một cột.
4. *Tính* ME, MAE và trường hợp tệ nhất cho mỗi loại và cho cả 24.
5. *Viết một quy tắc* để sửa chương trình: "với một alcohol, hãy trừ đi ...". Mỗi loại một con số.
6. **Thử.** Hãy lấy mười hai phân tử kia. Tính sai số của chúng, trước hết để nguyên, sau đó theo quy tắc của bạn. Tính MAE của cả hai.
7. *So sánh với một quy tắc kém hơn.* Lấy ME của cả 24 trừ khỏi từng phân tử trong mười hai phân tử. Làm thế có giúp được gì không?
8. **Quyết định.** Một người bạn đã tính một amine, một phân tử có nhóm $\ce{NH2}$. Bạn đưa cho người ấy số nào trong sáu con số của mình?

:::

::: figure fig:err-lab-kinds {fig=q2-12-lab-errors-by-kind width=1}
Sai số của cả 74 phân tử trong tệp theo số nguyên tử carbon. Ở vài loại, sai số là một đường nằm ngang, ở những loại khác nó dời đi theo chiều dài của mạch. Hãy xem hình này sau khi bạn tự vẽ.
:::

## So sánh

Hãy làm phần của mình trước. Đây là các con số của chúng tôi.

| Loại | ME của bốn phân tử | MAE | Tệ nhất | Hằng số sai bao nhiêu lần |
| --- | ---: | ---: | ---: | ---: |
| alkane | +1,8 | 1,8 | 2,6 | 2,0 |
| alkene | +4,2 | 4,2 | 4,4 | 5,4 |
| benzene mang mạch nhánh | +0,6 | 0,6 | 0,7 | 1,3 |
| alcohol | +6,3 | 6,3 | 6,7 | 13 |
| ketone | +1,0 | 1,0 | 1,4 | 1,5 |
| ester | −3,5 | 3,5 | 5,3 | 4,1 |
| cả 24 | +1,7 | 2,9 | 6,7 | 2,0 |

*Phép thử.* Mười hai phân tử kia để nguyên thì có MAE 2,6 kJ/mol. Sau quy tắc với sáu con số thì là 0,6. Sau quy tắc kém hơn với một con số thì lại là 2,6, vậy quy tắc ấy chẳng được việc gì.

*0,6 có phải là một con số công bằng không?* Có, vì không phân tử nào trong mười hai phân tử góp phần làm ra quy tắc. Nhưng cả mười hai đều thuộc cùng sáu loại ấy. Phép thử không nói gì về bất cứ loại nào khác.

*Amine.* Không số nào trong sáu số. Bạn phải nói với người bạn ấy: "Tôi không có danh sách nào cho việc này." Đó là câu khó nói nhất của bài thực hành này.

*Những mạch dài hơn cho biết gì.* Trong @fig:err-lab-kinds, sai số của các alkane giảm từ khoảng +2,6 ở ethane xuống +0,7 ở decane, và sai số của các alcohol cũng giảm. Vậy mỗi loại một con số chưa phải là lời cuối. Bạn có thể lấy cho mỗi loại một đường thẳng. Khi đó bạn sẽ có mười hai con số từ 24 phân tử, và bạn nên xem lại @law:err-two-lists trước khi làm thế.
