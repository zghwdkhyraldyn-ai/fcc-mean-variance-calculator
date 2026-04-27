import numpy as np

def calculate(list):
    # التأكد من أن القائمة تحتوي على 9 عناصر بالضبط
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")

    # تحويل القائمة إلى مصفوفة NumPy بأبعاد 3x3
    matrix = np.array(list).reshape(3, 3)

    # إجراء الحسابات المطلوبة على المحاور (axis 0, axis 1) والمصفوفة المسطحة (flattened)
    calculations = {
        'mean': [
            matrix.mean(axis=0).tolist(), 
            matrix.mean(axis=1).tolist(), 
            matrix.mean().tolist()
        ],
        'variance': [
            matrix.var(axis=0).tolist(), 
            matrix.var(axis=1).tolist(), 
            matrix.var().tolist()
        ],
        'standard deviation': [
            matrix.std(axis=0).tolist(), 
            matrix.std(axis=1).tolist(), 
            matrix.std().tolist()
        ],
        'max': [
            matrix.max(axis=0).tolist(), 
            matrix.max(axis=1).tolist(), 
            matrix.max().tolist()
        ],
        'min': [
            matrix.min(axis=0).tolist(), 
            matrix.min(axis=1).tolist(), 
            matrix.min().tolist()
        ],
        'sum': [
            matrix.sum(axis=0).tolist(), 
            matrix.sum(axis=1).tolist(), 
            matrix.sum().tolist()
        ]
    }

    return calculations
