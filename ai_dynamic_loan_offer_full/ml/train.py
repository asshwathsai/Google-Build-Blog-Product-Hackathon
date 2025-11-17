import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
import xgboost as xgb
import os
os.makedirs('ml/model', exist_ok=True)

def generate_synthetic(n=3000):
    df = pd.DataFrame({
        'median_monthly_income': np.random.lognormal(8,1,n),
        'monthly_expense_std': np.random.rand(n)*2000,
        'txn_count': np.random.randint(5,400,n),
    })
    df['default'] = ((df['median_monthly_income'] < 2000) | (df['monthly_expense_std']>1000)).astype(int)
    return df

if __name__=='__main__':
    df = generate_synthetic()
    X = df[['median_monthly_income','monthly_expense_std','txn_count']]
    y = df['default']
    X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2, random_state=42)
    dtrain = xgb.DMatrix(X_train, label=y_train)
    params = {'objective':'binary:logistic', 'eval_metric':'auc'}
    bst = xgb.train(params, dtrain, num_boost_round=50)
    bst.save_model('ml/model/xgb.model')
    print('Saved model to ml/model/xgb.model')
