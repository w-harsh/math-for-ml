{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "90e42aab-44b0-46a6-8726-538d63249c3b",
   "metadata": {},
   "source": [
    "Introduction to Regression Analysis\n",
    "\n",
    "Regression helps quantify relationships between variables. Simple linear regression models how 1 dependent variable changes in response to 1 independent variable. For example consider yrs of exp as x and expected salary as y, as yrs of exp or x increases, expected salary or y also increases. This suspected relationship is modeled by regression.\n",
    "\n",
    "Simple linear regression model is defined as,\n",
    "\n",
    "y = β0 + β1 * x + error\n",
    "\n",
    "here, \n",
    "y : The dependent variable, or the outcome to predict (expected salary).\n",
    "x : The independent variable, or the predictor used to explain y (yrs of exp).\n",
    "β0 : Intercept parameter, it is the theoretical average value of y when x is 0. Might not be sensible to equate x as 0 in some cases.\n",
    "β1 : Slope parameter, represents the theoretical change in average value y for one-unit change in x. If β1 is positive, then as x increases y tends to increase and if β1 is negative as x increases y tends to decrease. And if β1 is 0 then there is no LINEAR relationship between x and y. magnitude of β1 tells us about the strength of the linear relationship between x and y.\n",
    "error : Error term or residual, represents the difference in the actual y and the predicted value y-hat. Captures the variablility in y which cannot be explained by x. This could be due to randomness or measurement error. \n",
    "\n",
    "β0 + β1 * x is the deterministic part and error is the random component."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "8be44d05-fc19-43d8-b4b6-bf67e8f20a44",
   "metadata": {},
   "source": [
    "Population and Sample\n",
    "\n",
    "y =  β0 + β1 * x + error describes the relationship in the entire population. Commonly working on entire population is not feasible hence we draw a sample from the population and use the sample data to estimate the unknown population parameters β0 and β1.\n",
    "\n",
    "For sample regression.\n",
    "\n",
    "y-hat = b0 + b1 * x, here,\n",
    "\n",
    "y-hat : Predicted value of y for given value of x. Difference between the observed y in sample and its predicted value is the sample error/residual. "
   ]
  },
  {
   "cell_type": "markdown",
   "id": "f5f1d994-96fe-4ab9-a846-f3ba99812930",
   "metadata": {},
   "source": [
    "Method of Least Squares Estimation\n",
    "\n",
    "Simple linear regression aims to find a 'best' fit line that captures the relationship between predictor variable x and target variable y. \n",
    "For each data point (x, y) the line predicts value y-hat = β0 + β1 * x. Difference between actual value y and predicted value y-hat is the error/residual for that point.\n",
    "\n",
    "error = y - y-hat = y - (β0 + β1 * x)\n",
    "\n",
    "Error represents the vertical distance between the acutal data point and the line plotted.\n",
    "\n",
    "Summing residuals is not a good measure of fit because the positive residuals above the line and the negative residuals below the line could cancel each other. This could give a sum of residuals equal to 0 but still be a bad fit to our data. \n",
    "\n",
    "To overcome this cancellation, Sum of Squared Errors is used, where we square residual before summing them up. Method of Least Square Estimation states that the 'best' fitting line is the one that minimizes the Sum of Squared Errors. \n",
    "\n",
    "To do so we take partial derivatives of SSR w.r.t β0 and β1 and set both equal to 0. Then solving the system of 2 linear equations gives the formula for the estimated coefficients :\n",
    "\n",
    "Estimated slope β1-hat is,\n",
    "\n",
    "β1-hat = (∑(x - x-bar) * (y - y-bar))/ (∑(x - x-bar)^2)\n",
    "\n",
    "x-bar is the mean of predictor variable values, y-bar is the mean of target variable values. Numerator is the covariance between x and y and denominator is the variance in x. The slope tells how much y changes (covariance) relative to how much x changes (variance).\n",
    "\n",
    "Once the slope β1-hat is calculated, β0-hat can be calculated as,\n",
    "β0-hat = y-bar - β1-hat * x-bar\n",
    "\n",
    "This ensures that the line passes through the center of mass (x-bar, y-bar)."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "b88081e4-7eae-43de-8057-8ae0c164ac5f",
   "metadata": {},
   "source": [
    "Interpreting Regression Coefficients\n",
    "\n",
    "The Intercept β0-hat : Represents value of dependent variable y when independent variable x is equal to 0. If we plug x = 0 in the base equation of SLR, we get, y-hat = β0-hat - β1-hat * 0 = β0-hat.\n",
    "\n",
    "There are 2 types :\n",
    "1. Meaningful intercept : For example, consider we are predicting crop yeild (y) based on amount of fertilizer used (x). In this case we can set x = 0 which will predict the crop yeild given no fertilizer was used.\n",
    "2. Less meaningful intercept : For example, modelling human weight (y) according to height (x). Here setting x = 0 means zero height which is physically impossible. This value is far from the observed range of x values and leads to unrealistic predictions.\n",
    "\n",
    "The slope β1-hat : Quantifies the estimated change in dependent variable y as the independent variable x changes by one-unit.\n",
    "\n",
    "1. Direction : If β1-hat is positive then as x increases, y also increases. If β1-hat is negative then as x increases, y decreases. And if β1-hat is 0 then there is no linear relationship between x and y.\n",
    "2. Magnitude : Absolute value of β1-hat indicates the effect. Large absolute value implies that y changes more substantially for each unit change in x.\n",
    "\n",
    "For example, predicting monthly expense on ads (x, in thousands) and monthly sales (y, in thousand units), we find β1-hat = 2.5. This means for each 1,000 Rs spent on ads, monthly sales increase by and average of 2500 units. Likewise, predicting percentage (y, percent) based on hours studied (x), we found β1-hat = 5.0. Hence, for each additional hour studied we expect a 5 percent point increase in exam score."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "b6dcb0bf-2a27-4e3b-a4e7-63ca80ebab59",
   "metadata": {},
   "source": [
    "Model Evaluation Metrics (R-squared, MSE)\n",
    "\n",
    "To assess a model's performance quantitatively, specific metrics are required. Mean Squared Error (MSE) and R-squared (R^2) are used."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "73ab3227-776a-4f17-adce-034b467d320d",
   "metadata": {},
   "source": [
    "1. Mean Squared Error (MSE)\n",
    "   Measures the average discrepency between the observed actual values y and predicted values y-hat. Represents the average of squared difference between these values which are known as squared residuals or squared errors.\n",
    "   For n data points, MSE is,\n",
    "   MSE = (1/n) * ∑(y - y-hat)^2\n",
    "\n",
    "   A smaller MSE indicates models preds are closer to actual values. Units of MSE are squared of the dependent variable. For example if we want to predict the price of houses in dollars, MSE for such a model will be in dollars squared. MSE is prone to outliers, significant outliers can inflate MSE giving larger errors."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "1ae93497-278c-4b4e-b2d5-689335cffde7",
   "metadata": {},
   "source": [
    "2. Root Mean Squared Error (RMSE)\n",
    "   To address the issue of squared units RMSE is used which is just the square root of MSE. RMSE is less sensetive to outliers."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "9bc0db52-c41a-4b23-b27b-bdad50767ac3",
   "metadata": {},
   "source": [
    "3. R-squared Coefficient of Determination\n",
    "   R-squared measures the total variance in dependent variable y which can be explained by the independent variable x. It compares the variance in models errors to the total variance in the dependent variable.\n",
    "   R-Square = 1 - SS(res)/SS(tot), here,\n",
    "\n",
    "   SS(res) : Sum of Squared Residuals, SS(res) = ∑(y - y-hat)^2. Variance not explained by the model.\n",
    "   SS(tot) : Total Sum of Squares, SS(tot) = ∑(y - y-bar)^2. Total variance in dependent variable y.\n",
    "\n",
    "   R-Square values range from 0 to 1 :\n",
    "   1. If R-Square value is 1, then regression line fits the data perfectly.\n",
    "   2. If R-Square value is 0, model explains none of the variance in y.\n",
    "   3. Consider an R-Square of 0.65, this means that the model explains 65% of variability in dependent variable y. Remaining 35% is unexplained.\n",
    "   4. Negative values are less common, but they indicate poor choice of model."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "c7c8ad39-ca6a-4275-bc9a-e6b994298033",
   "metadata": {},
   "source": [
    "Choosing Metrics\n",
    "\n",
    "1. Use MSE and RMSE when you need to understand the magnitude of prediction errors in the units of the dependent variable. These are good to compare model performance on the same dataset predicting the same outcome.\n",
    "2. Use R-Square when you need to understand the proportion of variablility in dependent variable explained by the model. This provides a measure of goodness-of-fit expressed in percentage."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "325dfc4d-fb04-4489-a320-17670a327da9",
   "metadata": {},
   "source": [
    "Building Regression Models with Python"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "20c51106-d404-42e4-b485-c3cb447e95cb",
   "metadata": {},
   "source": [
    "Simple Linear Regression model where we assume that we have a pandas DataFrame with columns 'TargetVariable' (y) and 'PredictorVariable' (x)."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 80,
   "id": "c4ddd5a9-8ff5-43f2-87ae-a9148d3c48e9",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "                            OLS Regression Results                            \n",
      "==============================================================================\n",
      "Dep. Variable:         TargetVariable   R-squared:                       0.994\n",
      "Model:                            OLS   Adj. R-squared:                  0.993\n",
      "Method:                 Least Squares   F-statistic:                     1250.\n",
      "Date:                Thu, 17 Dec 2026   Prob (F-statistic):           4.49e-10\n",
      "Time:                        15:13:59   Log-Likelihood:                0.59434\n",
      "No. Observations:                  10   AIC:                             2.811\n",
      "Df Residuals:                       8   BIC:                             3.416\n",
      "Df Model:                           1                                         \n",
      "Covariance Type:            nonrobust                                         \n",
      "=====================================================================================\n",
      "                        coef    std err          t      P>|t|      [0.025      0.975]\n",
      "-------------------------------------------------------------------------------------\n",
      "Intercept             1.3933      0.174      8.001      0.000       0.992       1.795\n",
      "PredictorVariable     0.9921      0.028     35.350      0.000       0.927       1.057\n",
      "==============================================================================\n",
      "Omnibus:                        0.774   Durbin-Watson:                   3.233\n",
      "Prob(Omnibus):                  0.679   Jarque-Bera (JB):                0.679\n",
      "Skew:                           0.416   Prob(JB):                        0.712\n",
      "Kurtosis:                       2.033   Cond. No.                         13.7\n",
      "==============================================================================\n",
      "\n",
      "Notes:\n",
      "[1] Standard Errors assume that the covariance matrix of the errors is correctly specified.\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "C:\\Users\\harsh\\anaconda3\\Lib\\site-packages\\scipy\\stats\\_axis_nan_policy.py:531: UserWarning:\n",
      "\n",
      "kurtosistest only valid for n>=20 ... continuing anyway, n=10\n",
      "\n"
     ]
    }
   ],
   "source": [
    "import pandas as pd\n",
    "import numpy as np\n",
    "import statsmodels.formula.api as smf\n",
    "\n",
    "#sample data\n",
    "data = {'PredictorVariable' : np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),\n",
    "        'TargetVariable' : np.array([2.5, 3.1, 4.5, 5.2, 6.8, 7.1, 8.5 , 9.2, 10.1, 11.5])}\n",
    "df = pd.DataFrame(data)\n",
    "\n",
    "#defining model using formula syntax\n",
    "model_formula = 'TargetVariable ~ PredictorVariable'  #model TargetVariable as a function of PredictorVariable\n",
    "model = smf.ols(formula=model_formula, data=df)\n",
    "\n",
    "#fit the model\n",
    "results = model.fit()\n",
    "\n",
    "#get the summary\n",
    "print(results.summary())"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "a84920ae-b974-47fb-8f4a-a3d46808fda8",
   "metadata": {},
   "source": [
    "1. Model Fit : R-Square(99.4%) and Adjusted R-Square value(99.3%), indicating the proportion of variance explained by the model. We also get the F-stat and associated p-value testing the overall significane of the model.\n",
    "2. Coefficients Table :\n",
    "   1. coef : Estimated values for intercept (β0-hat) and coefficient (β1-hat) for the PredictorVariable β1.\n",
    "   2. std err :  Error of estimates, indicating the variablility.\n",
    "   3. t : t-stat used to test if each coefficient is significantly different from zero.\n",
    "   4. P>|t| : p-value associated with the t-stat.\n",
    "   5. [0.025, 0.975] : 95% confidence interval.\n",
    "3. Assumption Tests  : This provides information regarding potential issues like multicolineartiy, heteroscedasticity, Omnibus, Jarque-Bera test for normality of residuals, Condition Number etc.\n",
    "\n",
    "This provides a detailed summary which helps understand the statistical properties and significane of the relationships within your data."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "4b9952ca-8a3b-4020-a8da-c71b3d05d720",
   "metadata": {},
   "source": [
    "Using Scikit-learn for Regression"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 84,
   "id": "df086c1e-eca4-456a-aff6-314354b3388c",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Mean Squared Error is 0.0520\n",
      "R-Squared value is 0.9936\n"
     ]
    }
   ],
   "source": [
    "import pandas as pd\n",
    "import numpy as np\n",
    "from sklearn.linear_model import LinearRegression\n",
    "from sklearn.metrics import mean_squared_error, r2_score\n",
    "\n",
    "#sample data\n",
    "data = {'PredictorVariable' : np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),\n",
    "        'TargetVariable' : np.array([2.5, 3.1, 4.5, 5.2, 6.8, 7.1, 8.5 , 9.2, 10.1, 11.5])}\n",
    "df = pd.DataFrame(data)\n",
    "\n",
    "#preparing data\n",
    "X = df[['PredictorVariable']] #X needs to be a 2D array or DataFrame hence the double brackets\n",
    "y = df['TargetVariable']\n",
    "\n",
    "#initialize the model\n",
    "sk_model = LinearRegression()\n",
    "\n",
    "#fit the model\n",
    "sk_model.fit(X, y)\n",
    "\n",
    "#get the estimated coefficients\n",
    "intercept = sk_model.intercept_  #Beta0\n",
    "coefficent = sk_model.coef_[0]   #Beta1(array)\n",
    "\n",
    "#making preds\n",
    "y_pred = sk_model.predict(X)\n",
    "\n",
    "#evals\n",
    "mse = mean_squared_error(y, y_pred)\n",
    "r2 = r2_score(y, y_pred)\n",
    "\n",
    "print(f'Mean Squared Error is {mse:.4f}')\n",
    "print(f'R-Squared value is {r2:.4f}')"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "ed2bb4d3-b7f2-4d51-a436-0ca7d17c6a99",
   "metadata": {},
   "source": [
    "Using Linear Regression to predict vehicle gas milage based on vehicle weight."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 87,
   "id": "1ac1350b-7beb-4502-b0a9-2c5937b6659f",
   "metadata": {},
   "outputs": [],
   "source": [
    "mtcars = pd.read_csv('mtcars.csv')"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 89,
   "id": "67764da4-443a-4c69-8a8b-16279720f8a5",
   "metadata": {},
   "outputs": [],
   "source": [
    "import numpy as np\n",
    "import pandas as pd\n",
    "import matplotlib\n",
    "import matplotlib.pyplot as plt\n",
    "import scipy.stats as stats"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 91,
   "id": "7ccaf6c5-750a-409c-b21f-116b94bf102a",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "image/png": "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+Zu/GVdddVV873vfi1/4hV846Xv27dsXIyMj8b73vS8+97nPxV/+5V/GBz/4wTjvvPPm9d9DKhayD49zLP7c+eefH5/61Kcin89HRMRnP/vZuPrqq+Pxxx+P173udSe83jF4ovnuw+Mcgyf3yCOPxB/90R/Ftm3bZn2dY/HU5roPj3Ms/n+ve93rolqtznyfy+VO+VrH4MnNZx8etyzHYJtFiYj2/fffP+trHnrooXZEtKemppZlpm506NChdkS09+7de8rXfPjDH26/9rWv7Vi74YYb2pdccslSj9cV5rIPHYun19/f3/7jP/7jk25zDM7NbPvQMXhqR44caQ8NDbUffPDB9o4dO9q//uu/fsrXOhZPbj770LHY6bd/+7fbF1100Zxf7xg80Xz34XIegy7pWUZvfOMbY2BgIK644op46KGHsh5nRTl8+HBERKxfv/6Ur/mrv/qruOqqqzrWSqVSPProo/F//+//XdL5usFc9uFxjsUTtVqtuO++++Lo0aOxffv2k77GMTi7uezD4xyDJ7rxxhvjH/7DfxjFYvG0r3Usntx89uFxjsX/r16vx+bNm+OCCy6If/pP/2l8//vfP+VrHYMnN599eNxyHIMu6VkGAwMD8Ud/9Efxpje9KY4dOxb/6T/9p7jiiitiYmIi3va2t2U9Xuba7Xbccsst8da3vjVe//rXn/J1Bw8ejI0bN3asbdy4MV544YX48Y9/HAMDA0s96oo1133oWDzRk08+Gdu3b4+f/exnce6558b9998fF1544Ulf6xg8ufnsQ8fgyd13333xrW99Kx555JE5vd6xeKL57kPHYqe3vOUt8Wd/9mdRKBTiRz/6UXziE5+ISy+9NJ566qn4O3/n75zwesfgiea7D5fzGBT8y2B4eDiGh4dnvt++fXvs378//v2///er8v9UXu5DH/pQfOc734mvf/3rp31tT09Px/ftv31Q9MvXV5u57kPH4omGh4fjiSeeiGeeeSa++MUvxnXXXRd79+49ZbA6Bk80n33oGDzR/v3749d//dfjgQceiFe+8pVzfp9j8f9byD50LHbauXPnzH9+wxveENu3b4/BwcH47Gc/G7fccstJ3+MY7DTffbicx6BLejJyySWXRL1ez3qMzN10003x5S9/OR566KE4//zzZ33tpk2b4uDBgx1rhw4dijVr1pz0b86rxXz24cms9mPx7LPPjnw+H29+85tjz549cdFFF8VnPvOZk77WMXhy89mHJ7Paj8HHHnssDh06FG9605tizZo1sWbNmti7d2/8/u//fqxZsyZardYJ73EsdlrIPjyZ1X4svtQv/MIvxBve8IZT7g/H4Omdbh+ezFIdg87wZ+Txxx9flf/cdVy73Y6bbrop7r///piYmIgLLrjgtO/Zvn17fOUrX+lYe+CBB+LNb35zvOIVr1iqUVeshezDk1ntx+LLtdvtOHbs2Em3OQbnZrZ9eDKr/Ri84oor4sknn+xYe+973xuvfe1r4yMf+chJ7/LhWOy0kH14Mqv9WHypY8eOxV//9V/HP/gH/+Ck2x2Dp3e6fXgyS3YMLvnHghN05MiR9uOPP95+/PHH2xHRvvPOO9uPP/54+3/9r//Vbrfb7Y9+9KPt97znPTOv/w//4T+077///natVmt/97vfbX/0ox9tR0T7i1/8YlZ/hMx94AMfaPf19bUnJibaBw4cmPn66U9/OvOal+/H73//++1XvepV7d/4jd9of+9732v/yZ/8SfsVr3hF+wtf+EIWf4TMLWQfOhY73Xrrre2HH364vW/fvvZ3vvOd9m233dY+66yz2g888EC73XYMzsV896FjcG5efocZx+L8nW4fOhY7/at/9a/aExMT7e9///vtb37zm+1/9I/+UXvt2rXtH/zgB+122zE4F/Pdh8t5DAr+BTh+G6WXf1133XXtdrvdvu6669o7duyYef2nP/3p9uDgYPuVr3xlu7+/v/3Wt761/ed//ufZDL9CnGz/RUT7nnvumXnNy/dju91uT0xMtN/4xje2zz777PYv/uIvtu++++7lHXwFWcg+dCx2+tVf/dX21q1b22effXb7vPPOa19xxRUzodpuOwbnYr770DE4Ny+PVcfi/J1uHzoWO7373e9uDwwMtF/xile0N2/e3L722mvbTz311Mx2x+DpzXcfLucx2NNu/+0nLAAAgOT40C4AACRM8AMAQMIEPwAAJEzwAwBAwgQ/AAAkTPADAEDCBD8AACRM8AMAQMIEPwAAJEzwA7Bk/vRP/zRe/epXZz0GwKom+AEAIGGCH4B5+cpXvhKvfvWr48UXX4yIiCeeeCJ6enri3/ybfzPzmhtuuCEGBgbive99bxw+fDh6enqip6cndu/endHUAKvXmqwHAKC7vO1tb4sjR47E448/Hm9605ti79698ZrXvCb27t0785qJiYm49dZbo91ux2/91m/F008/HRER5557blZjA6xazvADMC99fX3x9//+34+JiYmI+Hnc/8Zv/EZ8+9vfjiNHjsTBgwejVqvFVVddFX19fdHT0xObNm2KTZs2CX6ADAh+AObtsssui4mJiWi32/EXf/EXcfXVV8frX//6+PrXvx4PPfRQbNy4MV772tdmPSYA4ZIeABbgsssuiz/5kz+Jb3/723HWWWfFhRdeGDt27Ii9e/fG1NRU7NixI+sRAfhbzvADMG/Hr+P/vd/7vdixY0f09PTEjh07YmJiIiYmJmaC/+yzz45Wq5XxtACrm+AHYN6OX8f/uc99Li677LKI+PlfAr71rW9FrVabWfvFX/zFePbZZ+O//bf/Fj/+8Y/jpz/9aXZDA6xSgh+ABbn88suj1WrNxH1/f39ceOGFcd5558Uv/dIvRUTEpZdeGu9///vj3e9+d5x33nlxxx13ZDgxwOrU026321kPAQAALA1n+AEAIGGCHwAAEib4AQAgYYIfAAASJvgBACBhgh8AABIm+AEAIGGCHwAAEib4AQAgYYIfAAASJvgBACBh/w/BCbKruwNc+gAAAABJRU5ErkJggg==",
      "text/plain": [
       "<Figure size 900x900 with 1 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "%matplotlib inline\n",
    "mtcars.plot(kind='scatter',\n",
    "            x='wt',\n",
    "            y='mpg',\n",
    "            figsize=(9,9),\n",
    "            color='black')\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "2f6d765e-78f5-4303-9f29-9caf311c8f53",
   "metadata": {},
   "source": [
    "Plot shows a rough linear relationship between weight and mpg. \n",
    "\n",
    "Now we can load linear regression model to fit a line to this data."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 94,
   "id": "d60bb701-3f7a-48ec-a8f5-f691ce3273b2",
   "metadata": {},
   "outputs": [],
   "source": [
    "from sklearn import linear_model"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 95,
   "id": "3d80237f-0392-4293-9d3c-3199b4bedb1a",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "37.28512616734204\n",
      "[-5.34447157]\n"
     ]
    }
   ],
   "source": [
    "#initialise model\n",
    "regression_model = linear_model.LinearRegression()\n",
    "\n",
    "#training model\n",
    "regression_model.fit(X=pd.DataFrame(mtcars['wt']),\n",
    "                     y=mtcars['mpg'])\n",
    "\n",
    "#y-intercept \n",
    "print(regression_model.intercept_)\n",
    "\n",
    "#model coefficients\n",
    "print(regression_model.coef_)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "ab385b50-83ef-4c9f-8f15-a583335d31ac",
   "metadata": {},
   "source": [
    "The interecept (37.285) and coefficient (-5.344) used to create the best fit line. \n",
    "\n",
    "Model fiting the line mpg = 37.285 - 5.344 * wt\n",
    "\n",
    "Checking proportion of variance explained by the model."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 99,
   "id": "cf451aa6-d441-425e-8b84-b662c13258f7",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "0.7528327936582646"
      ]
     },
     "execution_count": 99,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "regression_model.score(X=pd.DataFrame(mtcars['wt']),\n",
    "                     y=mtcars['mpg'])"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "58147b8a-3456-48cf-9779-2bf9dcec8d78",
   "metadata": {},
   "source": [
    "This is the R-Square score which is always between 0 and 1. In this case, car weight explain 75% of variance in the mpg. "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 102,
   "id": "9f8bcf2e-b01d-4a1b-b201-45dee49f8f9c",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "count    3.200000e+01\n",
       "mean    -4.996004e-15\n",
       "std      2.996352e+00\n",
       "min     -4.543151e+00\n",
       "25%     -2.364709e+00\n",
       "50%     -1.251956e-01\n",
       "75%      1.409561e+00\n",
       "max      6.872711e+00\n",
       "Name: mpg, dtype: float64"
      ]
     },
     "execution_count": 102,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "#manually calculating R-Squared\n",
    "\n",
    "train_prediction =  regression_model.predict(X = pd.DataFrame(mtcars['wt']))\n",
    "\n",
    "#actual - preds = residuals\n",
    "residuals = mtcars['mpg'] - train_prediction\n",
    "residuals.describe()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 104,
   "id": "3bf7df12-adae-459a-8c66-69412f187424",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "0.7528327936582646"
      ]
     },
     "execution_count": 104,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "#R-Square = 1 - (SS(res)/SS(tot))\n",
    "\n",
    "#SS(res) : Sum of squares of residuals\n",
    "SSRes = (residuals**2).sum()\n",
    "\n",
    "#SS(tot) : Sum of squares of difference between each data point and mean of the data\n",
    "SSTot = ((mtcars['mpg'] -  mtcars['mpg'].mean())**2).sum()\n",
    "\n",
    "#R-Square \n",
    "1 - (SSRes/SSTot)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "6702eed9-28b7-48a3-b3ff-85a74d2c7545",
   "metadata": {},
   "source": [
    "Fitting a line on our scatterplot to get a sense of how well it fits the data"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 107,
   "id": "307e5769-35ad-4d53-8baa-16416a568f5d",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "image/png": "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P6yampqGB4DuEamBup09TtOAM3689M477XpJAOhWnbos1atXKBPVrw5ef5jGbZfLFTbjwwQuS8HJvF5vqzOrOnJzvK4cp+klqrffliZNavdLA0CLon6fmy1btnTmaQAirKCgQHl5eWF3Nc7OzlZBQUHUjtN0mvjkydLrr0vTpnWoBACImE7fofj48ePatWuXDhw4oFOnToVtu+qqqyJSXCRw5gY9QaQG6nblOE3P4Lz6qjRzZqdLAdDDdeX7u1PhpqioSN/97nf15ZdfNj+gDS5FNUa4AaKnacApKpI8HjO1AIhtUZ8tddttt+m6667T/v37derUqbCHnYINgOhq+quS1ys984yZWgD0XJ0KNwcOHNCSJUs0vCOr5wHoEZoGnPnzpVWrjJQCoIfqVLj513/9VxUXF0e4FABO0TTg3HyztHatmVoA9DydGnPz1Vdf6brrrtPQoUN1wQUXqE+fPmHbb7/99nYdZ8WKFXrxxRf197//XfHx8Zo6daoefvjhsLulWpalBx54QKtWrVJVVZUmTZqkJ554otndkVvDmBvAnKZjcNaskW680UwtAGJL1KeCP//88/L5fIqPj1dxcXHDvW2kugHF7Q03JSUlWrhwoS6++GKdPHlSP/nJTzR79mx98MEHGjBggCTpkUce0aOPPqqnn35amZmZevDBBzVr1ix9+OGHSkhI6Ez5AKKk6TTx735XOn5cuukmczUBcL5OnblJSUnR7bffrh//+MdhN/Trqi+++ELDhg1TSUmJLrvsMlmWpbS0NC1evFh33323JKm2tlbDhw/Xww8/rJtvvvm0x+TMDWBe0zM4Tzwh3XqrmVoAxIaoz5Y6ceKErr/++ogGG0mqrq6WJA0ePFiStGfPHlVUVGj27NkN+8TFxWn69OnaunVri8eora0NW/6BJSAA85r+CrVwofToo2ZqAeB8nUon8+bN07p16yJaiGVZWrJkiaZNm6bzzz9fklRRUSFJzWZlDR8+vGFbUytWrFBSUlLDY+TIkRGtE4hlgUBAhYWFKi0tjfprNw04//7v0kMPRb0MAD1Ap8bcBINBPfLII/L5fBo3blyzAcWPduJXsttuu027du3SG2+80Wybq8k57fp1q1qydOlSLVmypKFdU1NDwEGPV1lZqfz8/LDlFTwejwoKCpScnBy1OpqOwVm6VKqtle6/P2olAOgBOhVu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wg0AwDF69ZJOnQq133uv7iwOepbepgsAACCSXK66gHPmmXV/T042XRGijXADAHAcl0v67DPTVcAULksBAABHIdwAAABHIdwAAABHIdwAAABHIdwAAABHIdwAAABHIdwAAABHIdwAAABHIdwAAABHIdwAAABHIdwAAABHIdwAAABHIdwAAABHIdwAAABH6W26gO5mWZYkqaamxnAlAACgveq/t+u/xzvC8eHm4MGDkqSRI0cargQAAHTUwYMHlZSU1KHnOD7cDB48WJK0d+/eDn84TldTU6ORI0dq3759SkxMNF2OrfDZtI7PpmV8Lq3js2kdn03rqqurddZZZzV8j3eE48NNr151w4qSkpL4h9OKxMREPptW8Nm0js+mZXwureOzaR2fTevqv8c79JxuqAMAAMAYwg0AAHAUx4ebuLg43X///YqLizNdiu3w2bSOz6Z1fDYt43NpHZ9N6/hsWteVz8ZldWaOFQAAgE05/swNAADoWQg3AADAUQg3AADAURwdbn77299q9OjR6tevny666CK9/vrrpkuyhddee01z5sxRWlqaXC6XXnrpJdMl2cKKFSt08cUXKyEhQcOGDdPVV1+tDz/80HRZtrBy5UqNGzeu4V4cU6ZMUWFhoemybGnFihVyuVxavHix6VKMW7ZsmVwuV9gjJSXFdFm28Y9//EPf+c53dMYZZ6h///668MILtWPHDtNlGXf22Wc3+3fjcrm0cOHCdh/DseFm3bp1Wrx4sX7yk5/o3Xff1de//nXl5ORo7969pksz7ujRoxo/frwef/xx06XYSklJiRYuXKi3335bmzdv1smTJzV79mwdPXrUdGnGjRgxQg899JC2b9+u7du36/LLL9fcuXP1/vvvmy7NVrZt26ZVq1Zp3LhxpkuxjfPOO0/79+9veOzevdt0SbZQVVWlSy+9VH369FFhYaE++OAD/epXv9KgQYNMl2bctm3bwv7NbN68WZJ03XXXtf8glkNdcskl1oIFC8L6zjnnHOvHP/6xoYrsSZK1fv1602XY0oEDByxJVklJielSbCk5Odl68sknTZdhG4cPH7YyMjKszZs3W9OnT7fuuOMO0yUZd//991vjx483XYYt3X333da0adNMlxET7rjjDmvMmDHWqVOn2v0cR565OXHihHbs2KHZs2eH9c+ePVtbt241VBViTXV1tSR1al0TJwsGg1q7dq2OHj2qKVOmmC7HNhYuXKgrr7xS2dnZpkuxldLSUqWlpWn06NG64YYb9NFHH5kuyRZeeeUVTZw4Udddd52GDRumCRMm6A9/+IPpsmznxIkTevbZZ/X9739fLper3c9zZLj58ssvFQwGNXz48LD+4cOHq6KiwlBViCWWZWnJkiWaNm2azj//fNPl2MLu3bs1cOBAxcXFacGCBVq/fr3Gjh1ruixbWLt2rd555x2tWLHCdCm2MmnSJK1Zs0Y+n09/+MMfVFFRoalTp+rgwYOmSzPuo48+0sqVK5WRkSGfz6cFCxbo9ttv15o1a0yXZisvvfSSDh06pPnz53foeY5eOLNpyrMsq0PJDz3Xbbfdpl27dumNN94wXYptZGVlaefOnTp06JBeeOEFzZs3TyUlJT0+4Ozbt0933HGHNm3apH79+pkux1ZycnIa/n7BBRdoypQpGjNmjJ555hktWbLEYGXmnTp1ShMnTtTy5cslSRMmTND777+vlStX6rvf/a7h6uzjqaeeUk5OjtLS0jr0PEeeuRkyZIjcbnezszQHDhxodjYHaGrRokV65ZVXtGXLFo0YMcJ0ObbRt29fpaena+LEiVqxYoXGjx+vxx57zHRZxu3YsUMHDhzQRRddpN69e6t3794qKSnRb37zG/Xu3VvBYNB0ibYxYMAAXXDBBSotLTVdinGpqanNfjE499xzmfTSyCeffCK/368f/vCHHX6uI8NN3759ddFFFzWMsK63efNmTZ061VBVsDvLsnTbbbfpxRdf1KuvvqrRo0ebLsnWLMtSbW2t6TKMu+KKK7R7927t3Lmz4TFx4kR9+9vf1s6dO+V2u02XaBu1tbX629/+ptTUVNOlGHfppZc2u9VEIBDQqFGjDFVkP6tXr9awYcN05ZVXdvi5jr0stWTJEt14442aOHGipkyZolWrVmnv3r1asGCB6dKMO3LkiMrKyhrae/bs0c6dOzV48GCdddZZBisza+HChXr++ef18ssvKyEhoeHMX1JSkuLj4w1XZ9Y999yjnJwcjRw5UocPH9batWtVXFysoqIi06UZl5CQ0Gxc1oABA3TGGWf0+PFad955p+bMmaOzzjpLBw4c0IMPPqiamhrNmzfPdGnG/ehHP9LUqVO1fPlyfetb39Jf/vIXrVq1SqtWrTJdmi2cOnVKq1ev1rx589S7dyeiSjfN3LKFJ554who1apTVt29f62tf+xpTev/Xli1bLEnNHvPmzTNdmlEtfSaSrNWrV5suzbjvf//7Df+Xhg4dal1xxRXWpk2bTJdlW0wFr3P99ddbqampVp8+fay0tDTr2muvtd5//33TZdnGhg0brPPPP9+Ki4uzzjnnHGvVqlWmS7INn89nSbI+/PDDTj2fVcEBAICjOHLMDQAA6LkINwAAwFEINwAAwFEINwAAwFEINwAAwFEINwAAwFEINwAAwFEINwAAwFEINwAAwFEINwAc4+mnn9agQYNMlwHAMMINAABwFMINAFvbsGGDBg0apFOnTkmSdu7cKZfLpf/4j/9o2Ofmm29Wamqqvve976m6uloul0sul0vLli0zVDUAkzqxjjgARM9ll12mw4cP691339VFF12kkpISDRkyRCUlJQ37FBcXa+nSpbIsS/fdd58+/PBDSdLAgQNNlQ3AIM7cALC1pKQkXXjhhSouLpZUF2R+9KMf6b333tPhw4dVUVGhQCCg2bNnKykpSS6XSykpKUpJSSHcAD0U4QaA7c2YMUPFxcWyLEuvv/665s6dq/PPP19vvPGGtmzZouHDh+ucc84xXSYAm+CyFADbmzFjhp566im999576tWrl8aOHavp06erpKREVVVVmj59uukSAdgIZ24A2F79uJtf//rXmj59ulwul6ZPn67i4mIVFxc3hJu+ffsqGAwarhaAaYQbALZXP+7m2Wef1YwZMyTVBZ533nlHgUCgoe/ss8/WkSNH9N///d/68ssv9dVXX5krGoAxhBsAMWHmzJkKBoMNQSY5OVljx47V0KFDde6550qSpk6dqgULFuj666/X0KFD9cgjjxisGIApLsuyLNNFAAAARApnbgAAgKMQbgAAgKMQbgAAgKMQbgAAgKMQbgAAgKMQbgAAgKMQbgAAgKMQbgAAgKMQbgAAgKMQbgAAgKMQbgAAgKMQbgAAgKP8f+RlCFPLKMkzAAAAAElFTkSuQmCC",
      "text/plain": [
       "<Figure size 640x480 with 1 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "mtcars.plot(kind='scatter',\n",
    "            x='wt',\n",
    "            y='mpg',\n",
    "            color='black',\n",
    "            xlim=(0,7))\n",
    "\n",
    "#plot regression line\n",
    "plt.plot(mtcars['wt'],\n",
    "         train_prediction,\n",
    "         color='blue')\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "0a646b85-1ce9-49c0-a949-50df84cfc8ce",
   "metadata": {},
   "source": [
    "The line shows that as the car weight increases, the fuel economy decreases.\n",
    "\n",
    "Outliers can highly influence the model. Testing this by adding an outlier : super heavy but fuel efficient car and plotting a new model."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 110,
   "id": "899e90d6-de3c-4cbd-8956-e73022eaeaea",
   "metadata": {},
   "outputs": [],
   "source": [
    "mtcars_subset = pd.read_csv('mtcars.csv')\n",
    "\n",
    "super_car = pd.DataFrame({'mpg':50,'wt':10}, index=['super'])\n",
    "\n",
    "new_cars = pd.concat([mtcars_subset, super_car])"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 112,
   "id": "2d747ee7-b04d-450f-acf8-5e90db8e2858",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "image/png": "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yyOTyfS7zjzzzOSKBACAAnN40gVERGzYsCHuuuuumDt37n736uvr4+677+77+cgjjxzP0gAAoKAlvsK/c+fO+OhHPxrf/OY3o6ysbL/7xcXFUV5e3ndNnTo1gSoBAKAwJR74ly5dGh/+8Iejtrb2gPfXrl0b06ZNi+rq6rjiiiti+/btg87X09MT3d3d/S4AAJioEm3pWb16dTz99NOxYcOGA95ftGhRXHrppTFr1qzYvHlzfP7zn48PfehD8dRTT0VxcfEB37Ny5cq4+eabx7JsAAAoGJlcLpdL4oO3bNkSp59+ejzyyCNx2mmnRUTE/Pnz493vfnfccccdB3zP1q1bY9asWbF69eq4+OKLD/ianp6e6Onp6fu5u7s7Zs6cGV1dXTFlypRR/x4AAJCE7u7uKC0tHTLnJrbC/9RTT8X27dvjve99b99Yb29vrF+/PlatWhU9PT1RVFTU7z0VFRUxa9asaG1tHXDe4uLiAVf/AQBgokks8J933nmxadOmfmOf+MQn4p3vfGfccMMN+4X9iIhXXnkltmzZEhUVFeNVJgAAFLTEAn9JSUmccsop/caOPvroOPbYY+OUU06JnTt3xvLly+OSSy6JioqKeP755+Omm26K4447Li666KKEqgYAgMKSF/vwH0hRUVFs2rQp7r333nj11VejoqIizj333Lj//vujpKQk6fIAAKAgJPbQ7ngZ7sMMAABQSIabcxPfhx8AABg7Aj8AAKSYwA8AACkm8AMAQIoJ/AAAkGICPwAApJjADwAAKSbwAwBAign8AACQYgI/AACkmMAPAAApJvADAECKCfwAAJBiAj8AAKSYwA8AACkm8AMAQIoJ/AAAkGICPwAApJjADwAAKSbwAwBAign8AACQYgI/AACkmMAPAAApJvADAECKCfwAAJBiAj8AAKSYwA8AACkm8AMAQIoJ/AAAkGICPwAApJjADwAAKSbwAwBAign8AACQYgI/AACkmMAPAAApJvADAECKCfwAAJBiAj8AAKSYwA8AACkm8AMAQIoJ/AAAkGICPwAApJjADwAAKSbwAwBAign8AACQYgI/AACkmMAPAAApJvADAECKCfwAAJBiAj8AAKSYwA8AACkm8AMAQIoJ/AAAkGICPwAApJjADwAAKSbwAwBAign8AACQYgI/AACkmMAPAAApJvADAECKCfwAAJBiAj8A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g+9uMxph/5vfHLjdZs+eiE9+UtgHAPoTDchLo7X7zWjuojPUdpVnnz3sqQb0ox8NHOhzub373wMAHAyBn7w0WrvfDHee3t6ICy8cPNBfc82hfadMJuK3vx080C9efGifAQDwVgI/eWu0dr9pbGyM/+//+5OIyPVdvb1vRHNzU1+YP/zwiB/84NDqXbAgYvfuwVtuKioO7TMAAA6Wh3bJe8PZ/ebf/z3i/e+P2LFj7Or40pciPvvZsZsfAOBgDDfnOmmXvFdVVRXPPlsV1dVj+zktLRHnnTe2nwEAMN4EfhKXy0V89asRy5aN7ee0tUUM8QwvAEDq6OFnzO3aFfGJTwz8MOxhhx162L/yysH753M5YR8AmJis8HPIfve7iL/924iVK8fuM77xjYi/+Iuxmx8AIK0Efob07LMRt9wScZCb4wzb298e8eCDEX/8x2MzPwDARCbwT3C5XMTXvx5x1VVj9xmLFkV861sR06aN3WcAAHBgevhTbvfuiDvvHLx//lDCfk1NxLe/HfGHPwzcO//QQ8I+AEBSrPAXuFdeibjjjr17xI+Vdesizjln7OYHAGDsJLrCv3Llynjf+94XJSUlMW3atLjwwgvjueee6/eaXC4Xy5cvjxkzZsSkSZNi/vz58eyzzyZU8fj793+P+PjHB16hP+64Qwv7xx0X8eSTg+9uI+wDABSuRAP/unXrYunSpfHkk0/GmjVr4o033oiFCxfGrl27+l5z2223xe233x6rVq2KDRs2RHl5eSxYsCB2jOWRquMkl4tob4+4++6Bt61817v2tsyMxJFHRnzxixEdHQOH+d/9LuKMM0b3ewEAkD8yuVwul3QR+/zud7+LadOmxbp16+Kcc86JXC4XM2bMiGXLlsUNN9wQERE9PT0xffr0uPXWW+PKK68ccs7hHjk8Hnp7I/7szyJWrx6d+aqqIj73uYglSyKOOGJ05gQAoDAMN+fm1UO7XV1dERExderUiIjYvHlzbNu2LRYuXNj3muLi4pg3b1488cQTB5yjp6cnuru7+1354je/Obiwf+65ET/+ccSePQdenc9m97b7CPsAAAwkbx7azeVycd1118UHP/jBOOWUUyIiYtu2bRERMX369H6vnT59erzwwgsHnGflypVx8803j22xIzR79t7tKVet2tsXf845ER/4wN4+egAAGAt5E/ivvvrq+MUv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DwAAKSbwAwBAign8AACQYgI/AACkmMAPAAApJvADAECKCfwAAJBiAj8AAKSYwA8AACkm8AMAQIoJ/AAAkGICPwAApJjADwAAKSbwAwBAign8AACQYgI/AACkmMAPAAApJvADAECKCfwAAJBiAj8AAKSYwA8AACkm8AMAQIoJ/AAAkGICPwAApJjADwAAKSbwAwBAign8AACQYgI/AACkmMAPAAApJvADAECKCfwAAJBiAj8AAKSYwA8AACkm8AMAQIoJ/AAAkGICPwAApNjhSRcAMFFls9lob2+PysrKqKqqGrP3ADCxWeEHGGcdHR1RX18fNTU1sXjx4qiuro76+vro7Owc1fcAQITADzDuGhoaoqWlpd9YS0tLLFmyZFTfAwAREZlcLpdLuoix1N3dHaWlpdHV1RVTpkxJuhxggstms1FTUzPo/be26ozkPQCk33BzrhV+gHHU3t4+6P22trZReQ8A7CPwA4yjOXPmDHq/srJyVN4DAPskGvjXr18f559/fsyYMSMymUx8//vf73c/l8vF8uXLY8aMGTFp0qSYP39+PPvss8kUCzAKqquro66uLoqKivqNFxUVRV1d3QFbc0byHgDYJ9HAv2vXrjjttNNi1apVB7x/2223xe233x6rVq2KDRs2RHl5eSxYsCB27NgxzpUCjJ7Gxsaora3tN1ZbWxuNjY2j+h4AiMijh3YzmUw88MADceGFF0bE3tX9GTNmxLJly+KGG26IiIienp6YPn163HrrrXHllVcOa14P7QL5qrW1Ndra2g5qT/2RvAeAdBpuzs3bg7c2b94c27Zti4ULF/aNFRcXx7x58+KJJ54YduAHyFdVVVUHHdpH8h4AJra8Dfzbtm2LiIjp06f3G58+fXq88MILA76vp6cnenp6+n7u6uqKiL3/AgIAgLTYl2+HatjJ28C/TyaT6fdzLpfbb+zNVq5cGTfffPN+4zNnzhz12gAAIGk7duyI0tLSAe/nbeAvLy+PiL0r/RUVFX3j27dv32/V/81uvPHGuO666/p+3rNnT3R0dMSxxx476D8UJpru7u6YOXNmbNmyxbMNDMrvCgfD7wvD5XeFg+H35cByuVzs2LEjZsyYMejr8jbwz549O8rLy2PNmjXxnve8JyIidu/eHevWrYtbb711wPcVFxdHcXFxv7FjjjlmLEstaFOmTPH/OAyL3xUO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",
      "text/plain": [
       "<Figure size 900x900 with 1 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "#initialise model\n",
    "regression_model = linear_model.LinearRegression()\n",
    "\n",
    "#train the model \n",
    "regression_model.fit(X = pd.DataFrame(new_cars['wt']),\n",
    "                     y = new_cars['mpg'])\n",
    "train_prediction2 = regression_model.predict(X = pd.DataFrame(new_cars['wt']))\n",
    "\n",
    "#plot the new model\n",
    "new_cars.plot(kind='scatter',\n",
    "            x='wt',\n",
    "            y='mpg',\n",
    "            figsize=(9,9),\n",
    "            color='black', xlim=(1,11), ylim=(10,52))\n",
    "\n",
    "#plot regression line\n",
    "plt.plot(new_cars['wt'],\n",
    "         train_prediction2,\n",
    "         color='blue')\n",
    "plt.show()                                "
   ]
  },
  {
   "cell_type": "markdown",
   "id": "150db212-5ef9-44b8-a69b-f8ea8a507fb9",
   "metadata": {},
   "source": [
    "A large outlier severely affects the way the model fitted a line through the data. In a well behaved model we would normally like the residuals to be roughly normally distributed. We would want an even spread of data above and below the regression line. \n",
    "\n",
    "Noramlity of residuals can be checked by a Quantile-Quantile (Q-Q) plot. "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 115,
   "id": "0ac66f31-4913-42fa-8231-25b5f45bf69b",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "image/png": "iVBORw0KGgoAAAANSUhEUgAAAv8AAAMICAYAAABfG4o3AAAAOXRFWHRTb2Z0d2FyZQBNYXRwbG90bGliIHZlcnNpb24zLjkuMiwgaHR0cHM6Ly9tYXRwbG90bGliLm9yZy8hTgPZAAAACXBIWXMAAA9hAAAPYQGoP6dpAACAIElEQVR4nOzdeVhU5f/G8XtExR3NFQWXsixLc2vRxB33LdJMzaXNTCvNNs1MbbNs07KyTU0tMw3NXbFcILWy9NviWqEiYmopuKIO5/fH84NEQBmY4cww79d1ccE5c+bMh9Ncds/Dcz6Pw7IsSwAAAADyvQJ2FwAAAAAgbxD+AQAAAD9B+AcAAAD8BOEfAAAA8BOEfwAAAMBPEP4BAAAAP0H4BwAAAPwE4R8AAADwE4R/AAAAwE8Q/gEgD8yYMUMOhyPtq2DBggoJCdE999yj+Ph4t76Ww+HQww8/7Lbz7dmzRw6HQ6+//vplj039Pffs2ZO2b+DAgapevXq646pXr66BAwembR84cEDjxo3T1q1b3VP0RfVc7rqvXbtWDodDa9eudfk1NmzYoHHjxunYsWPuKxwAPKSg3QUAgD+ZPn26rr32Wp0+fVrr16/XhAkTtG7dOv36668qXry43eXlWqdOnbRx40YFBwdf8rgFCxaoVKlSadsHDhzQ+PHjVb16ddWrV8/tdXnyum/YsEHjx4/XwIEDVbp0afcUDAAeQvgHgDx0ww03qFGjRpKkli1byul06oUXXtDChQvVt2/fTJ9z6tQpFStWLC/LzLHy5curfPnylz2ufv36eVDNf3Jy3QEgP2LaDwDY6NZbb5Uk7d27V5KZIlOiRAn9+uuvatu2rUqWLKnWrVtLkv79918NGTJEVapUUeHChXXllVdq9OjRSk5OzvTcH3zwga655hoFBgaqdu3a+uKLL9I9fvjwYQ0ZMkS1a9dWiRIlVKFCBbVq1UrR0dGZni8lJUUvvfSSqlatqiJFiqhRo0b65ptv0h2T2bSfzFw47Wft2rW66aabJEn33HNP2hSdcePGadasWXI4HNq4cWOGczz//PMqVKiQDhw4cMnXyszF1z0rixYtUuPGjVWsWDGVLFlS4eHh6WoZN26cnnzySUlSjRo10mrPyfQhAMgLhH8AsNEff/whSelGy8+ePauuXbuqVatW+vrrrzV+/HidOXNGLVu21MyZMzVixAgtXbpUd999tyZOnKiIiIgM5120aJHefvttPf/885o/f76qVaum3r17a/78+WnH/Pvvv5KksWPHaunSpZo+fbquvPJKtWjRItPwOmXKFK1YsUKTJk3S7NmzVaBAAXXo0CHTYO6KBg0aaPr06ZKkZ599Vhs3btTGjRt1//33q1evXqpUqZLefffddM85f/68PvjgA91+++2qXLmyy6+Z2XW/2Oeff65u3bqpVKlSmjNnjj755BMdPXpULVq0UExMjCTp/vvv1yOPPCJJioyMTKu9QYMGLtcEAHnCAgB43PTp0y1J1qZNm6xz585Zx48ft5YsWWKVL1/eKlmypHXw4EHLsixrwIABliRr2rRp6Z4/depUS5L15Zdfptv/6quvWpKsVatWpe2TZBUtWjTtnJZlWefPn7euvfZaq2bNmlnWeP78eevcuXNW69atrdtvvz1tf2xsrCXJqly5snX69Om0/UlJSdYVV1xhtWnTJsPvGRsbm7ZvwIABVrVq1dK9VrVq1awBAwakbf/444+WJGv69OkZ6ho7dqxVuHBh6++//07bN3fuXEuStW7duix/nwvrudx1X7NmjSXJWrNmjWVZluV0Oq3KlStbderUsZxOZ9r5jh8/blWoUMFq0qRJ2r7XXnstw+8MAN6KkX8AyEO33nqrChUqpJIlS6pz586qVKmSli9frooVK6Y77o477ki3/e2336p48eLq0aNHuv2pU2cunn7TunXrdOcMCAhQr1699Mcff2j//v1p+6dOnaoGDRqoSJEiKliwoAoVKqRvvvlG27dvz1B7RESEihQpkrZdsmRJdenSRevXr5fT6XTtQrjgoYcekiR99NFHafumTJmiOnXqqFmzZtk6R3ave6qdO3fqwIED6tevnwoU+O9/lSVKlNAdd9yhTZs26dSpU7n4rQDAHtzwCwB5aObMmbruuutUsGBBVaxYMdOuOMWKFUvXCUeS/vnnH1WqVEkOhyPd/goVKqhgwYL6559/0u2vVKlShvOm7vvnn38UEhKiN998U48//rgGDx6sF154QeXKlVNAQIDGjBmTafjP6pxnz57ViRMnFBQUdPkLkAMVK1ZUr1699MEHH2jkyJH6/fffFR0drQ8++CDb58jOdb9Q6vXM7LjKlSsrJSVFR48e9ZkbsQEgFeEfAPLQddddl9Z1JisXB3xJKlu2rL7//ntZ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rA4ePKi2bdum7QsMDFTz5s21YcOGvCjRp61du1YVKlTQNddcowceeECHDh2yuySvx3tO2rhxo4KCgnTLLbek7bv11lsVFBR02WvgL++5s2fP6qeffkr3PpGktm3bZnmNNm7cmOH4du3aafPmzTp37pzHavU2Obl2qerXr6/g4GC1bt1aa9as8WSZ+QLvudzh/ZZeYmKiJF0yt/nKe47wb5M///xT77zzjgYPHpzlMQcPHpQkVaxYMd3+ihUrpj2GzHXo0EGfffaZvv32W73xxhv68ccf1apVKyUnJ9tdmlfjPWeuQYUKFTLsr1ChwiWvgT+9544cOSKn0+nS++TgwYOZHn/+/HkdOXLEY7V6m5xcu+DgYH344Yf66quvFBkZqVq1aql169Zav359XpTss3jP5Qzvt4wsy9KIESPUtGlT3XDDDVke5yvvOcJ/Lo0bNy7TG2Mu/Nq8eXO65xw4cEDt27dXz549df/991/2NRwOR7pty7Iy7PM1OblurujVq5c6deqkG264QV26dNHy5cu1a9cuLV261I2/hT08fe0k3nOZ/a6Xuwb5+T2XFVffJ5kdn9l+f+DKtatVq5YeeOABNWjQQI0bN9Z7772nTp066fXXX8+LUn0a7znX8X7L6OGHH9Yvv/yiOXPmXPZYX3jPFbS7AF/38MMP66677rrkMdWrV0/7+cCBA2rZsqUaN26sDz/88JLPq1SpkiTzSTI4ODht/6FDhzJ8svQ1rl633AoODla1atW0e/dut53TLp68drznquuXX37R33//neGxw4cPu3QN8tN77mLlypVTQEBAhpHqS71PKlWqlOnxBQsWVNmyZT1Wq7fJybXLzK233qrZs2e7u7x8hfec+/jz++2RRx7RokWLtH79eoWEhFzyWF95zxH+c6lcuXIqV65cto6Nj49Xy5Yt1bBhQ02fPl0FClz6Dy81atRQpUqVFBUVpfr160sy80XXrVunV199Nde128mV6+YO//zzj+Li4tIFWl/lyWvHe05q3LixEhMT9cMPP+jmm2+WJH3//fdKTExUkyZNsv16+ek9d7HChQurYcOGioqK0u233562PyoqSt26dcv0OY0bN9bixYvT7Vu1apUaNWqkQoUKebReb5KTa5eZLVu25Mv3ljvxnnMff3y/WZalRx55RAsWLNDatWtVo0aNyz7HZ95zdt1p7G/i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lmVZ1pgxY6y2bdumOz4uLs6SZO3cudP66aefLEnWnj17sqwVAPIKI/8A4GF169ZN+zk4OFiS0qaj/PTTT5oxY4ZKlCiR9tWuXTulpKQoNjZW27dvV8GCBXXLLbeknaNs2bKqVauWtm/fnravcOHC6V7n559/lmVZuuaaa9Kde926dfrzzz+zXfvWrVsVEhKia665JtPHnU6nXnrpJdWtW1dly5ZViRIltGrVKu3bty/br7F9+3Y1btw43b6Lt7Njy5Yt6tatm6pVq6aSJUuqRYsWkpShlkv998iJn376SWvWrEl3na+99lpJ0p9//qkbb7xRrVu3Vp06ddSzZ0999NFHtt0PAgDc8AsAHlaoUKG0nx0OhyQznSb1+4MPPqhHH300w/OqVq2qXbt2ZXpOy7LSziWZG4wv3E5JSVFAQIB++umntCk6qUqUKJHt2osWLXrJx9944w299dZbmjRpkurUqaPixYtr+PDhOnv2bLZfIzsKFCiQYZrMhdOeTp48qbZt26pt27aaPXu2ypcvr3379qldu3YZarnUf4+cSElJUZcuXfTqq69meCw4OFgBAQGKiorShg0btGrVKr3zzjsaPXq0vv/+e9WoUSPHrwsAOUH4BwAbNWjQQL///rtq1qyZ6eO1a9fW+fPn9f3336tJkyaSzE22u3bt0nXXXZfleevXry+n06lDhw4pLCws02MKFy4sp9N5yfrq1q2r/fv3a9euXZmO/kdHR6tbt266++67JZkgvHv37kvWdrHrrrtOmzZtUv/+/dP2bdq0Kd0x5cuXT9dhyel06rffflPLli0lSTt27NCRI0f0yiuvKDQ0VJK0efPmbNeQKjvX5GINGjTQV199perVq6tgwcz/t+pwOHTbbbfptttu03PPPadq1appwYIFGjFihMs1AkBuMO0HAGz09NNPa+PGjRo6dKi2bt2q3bt3a9GiRXrkkUckSVdffbW6deumBx54QDExMfrf//6nu+++W1WqVFG3bt2yPO8111yjvn37qn///oqMjFRsbKx+/PFHvfrqq1q2bJkk09XnxIkT+uabb3TkyBGdOnUqw3maN2+uZs2a6Y477lBUVJRiY2O1fPlyrVixQpJUs2bNtFHt7du368EHH9TBgwddugbDhg3TtGnTNG3aNO3atUtjx47V77//nu6YVq1aaenSpVq6dKl27NihIUOG6NixY2mPV61aVYULF9Y777yjv/76S4sWLdILL7zgUh2p1yQ2NlZbt27VkSNHlJycfNnnDB06VP/++6969+6tH374QX/99ZdWrVqle++9V06nU99//71efvllbd68Wfv27VNkZKQOHz7s0gckAHAXwj8A2Khu3bpat26ddu/erbCwMNWvX19jxoxJm4suSdOnT1fDhg3VuXNnNW7cWJZladmyZemmr2Rm+vTp6t+/vx5//HHVqlVLXbt21ffff582Mt6kSRMNHjxYvXr1Uvny5TVx4sRMz/PVV1/ppptuUu/evVW7dm099dRTaaPjY8aMUYMGDdSuXTu1aNFClSpVUvfu3V26Br169dJzzz2np59+Wg0bNtTevXv10EMPpTvm3nvv1YABA9S/f381b95cNWrUSBv1l8xfBmbMmKF5/9feHds4CARhGP3PBeCIxAUQIDdBBCJ1IW7AgUMCuxIn1IBETkPoLr/oHFm6fa+CCT+NRruvV9q2zTRNeTweb82RJJfLJcMwpOu61HX9p2dLT6dT1nXNvu/p+z7n8znX6zXH4zGHwyFVVWVZlozjmKZpcrvd8nw+fRoGfMTX9+8jSgD4sPv9nnmes23bp0cB+Fds/gEAoBDiHwAACuHsBwAACmHzDwAAhRD/AABQCPEPAACFEP8AAFAI8Q8AAIUQ/wAAUAjxDwAAhRD/AABQiB/8oVb2CqK/cgAAAABJRU5ErkJggg==",
      "text/plain": [
       "<Figure size 900x900 with 1 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "plt.figure(figsize=(9, 9))\n",
    "stats.probplot(residuals, dist='norm', plot=plt)\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "f3aca8a2-0213-4e27-8a93-bc5fdee7e6fb",
   "metadata": {},
   "source": [
    "Normally when residuals are normally distributed they lie along the red line on the Q-Q plot. In this case, residuals bowed a bit away from the line on each end. This indicates that a simple straight line cannot justify the relationship between weight and mpg"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "96a6e228-6dbb-4fee-a48a-60b1cb4af9b0",
   "metadata": {},
   "source": [
    "After the model has made its predictions, it is time to evaluate how well the model performed. In this case we use RMSE, square root of the average of the squared errors (residuals)."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 119,
   "id": "c2f6331f-f62f-4912-8851-c5ca4adb207f",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "2.949162685955028"
      ]
     },
     "execution_count": 119,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "from sklearn.metrics import mean_squared_error\n",
    "\n",
    "RMSE = mean_squared_error(train_prediction, mtcars['mpg'])**0.5\n",
    "RMSE"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "38d39676-0d45-489e-95d5-c16bee1af8cb",
   "metadata": {},
   "source": [
    "Polynomial Regression\n",
    "\n",
    "Variables that have a non-linear relationship cannot be fit well with a staright line, in such cases we need to fit a curved line to the data by adding extra higher order terms. A linear regression model that involves higher order terms is Polynomial Regression"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 122,
   "id": "829db689-5e12-44db-9a57-4ccf37c2669d",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "intercept is 49.93081094945178\n",
      "coefficient is [-13.38033708   1.17108689]\n",
      "R-Square is 0.8190613581384095\n"
     ]
    }
   ],
   "source": [
    "#initialise the model\n",
    "poly_model = linear_model.LinearRegression()\n",
    "\n",
    "#making data frames, here weight values are squared\n",
    "predictors =  pd.DataFrame([mtcars['wt'],\n",
    "                            mtcars['wt']**2]).T\n",
    "\n",
    "#train the model\n",
    "poly_model.fit(X = predictors, \n",
    "               y = mtcars['mpg'])\n",
    "\n",
    "#intercept\n",
    "intercept = poly_model.intercept_\n",
    "print(f'intercept is {intercept}')\n",
    "\n",
    "#coefficient\n",
    "coefficient = poly_model.coef_\n",
    "print(f'coefficient is {coefficient}')\n",
    "\n",
    "#R-Square\n",
    "r_2 = poly_model.score(X = predictors,\n",
    "                 y = mtcars['mpg'])\n",
    "print(f'R-Square is {r_2}')"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 124,
   "id": "50e5c5bd-81e8-4124-9d8e-119589ab4aa4",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "C:\\Users\\harsh\\anaconda3\\Lib\\site-packages\\sklearn\\base.py:493: UserWarning:\n",
      "\n",
      "X does not have valid feature names, but LinearRegression was fitted with feature names\n",
      "\n"
     ]
    },
    {
     "data": {
      "image/png": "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",
      "text/plain": [
       "<Figure size 900x900 with 1 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "#plotting a curve\n",
    "poly_line_range = np.arange(1.5, 5.5, 0.1)\n",
    "\n",
    "#get first and second order predictions from the range\n",
    "poly_predicts = pd.DataFrame([poly_line_range,\n",
    "                              poly_line_range**2]).T\n",
    "\n",
    "#get y values\n",
    "y_values = poly_model.predict(X = poly_predicts)\n",
    "\n",
    "mtcars.plot(kind='scatter',\n",
    "            x='wt',\n",
    "            y='mpg',\n",
    "            figsize=(9, 9),\n",
    "            color='black',\n",
    "            xlim=(0,7))\n",
    "\n",
    "#plot the curve\n",
    "plt.plot(poly_line_range, \n",
    "         y_values,\n",
    "         color='blue')\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 125,
   "id": "514a330c-5bd0-435b-9ef2-df3f5231d67c",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "2.5233004724610786"
      ]
     },
     "execution_count": 125,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "#RMSE for new model\n",
    "preds = poly_model.predict(X=predictors)\n",
    "RMSE = mean_squared_error(preds, mtcars['mpg'])**0.5\n",
    "RMSE"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "972d839e-5f04-4b93-a9fc-cd4c041f44c2",
   "metadata": {},
   "source": [
    "The quadratic function fits the data a little better than the linear function. Hence the RMSE improves from 2.9 to 2.5."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "d4f1c5e2-ba7f-493c-a521-a0858a4db138",
   "metadata": {},
   "source": [
    "Example 2\n",
    "\n",
    "Interpret from data that is tracking advertising spending (in thousand dollars) and corresponding sales (in thousand units)."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 130,
   "id": "b9c1404d-6920-441b-80dc-df63583efed7",
   "metadata": {},
   "outputs": [],
   "source": [
    "import pandas as pd\n",
    "import numpy as np\n",
    "import plotly.express as px\n",
    "import plotly.graph_objects as go\n",
    "from sklearn.linear_model import LinearRegression\n",
    "from sklearn.metrics import mean_squared_error, r2_score\n",
    "import statsmodels.api as sm"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 132,
   "id": "f5c70bf6-4065-476b-8a57-c3f04025ddba",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "   AdvertisingSpend      Sales\n",
      "0          3.745401  64.928536\n",
      "1          9.507143  79.378271\n",
      "2          7.319939  71.381577\n",
      "3          5.986585  66.454236\n",
      "4          1.560186  47.287949\n"
     ]
    }
   ],
   "source": [
    "#generating synthetic data\n",
    "np.random.seed(42)\n",
    "\n",
    "#spending from 0 to 10,000 dollars\n",
    "advertising_spend = np.random.rand(50)*10\n",
    "\n",
    "#sales = 50 + 3 * spend + noise\n",
    "sales = 50 + 3 * advertising_spend + np.random.randn(50)*5\n",
    "\n",
    "#creating data frame\n",
    "data = pd.DataFrame({'AdvertisingSpend': advertising_spend, 'Sales': sales})\n",
    "print(data.head())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 134,
   "id": "bec00ecc-8e84-48d9-9ba4-e68c775b4389",
   "metadata": {},
   "outputs": [
    {
     "ename": "ValueError",
     "evalue": "\nImage export using the \"kaleido\" engine requires the kaleido package,\nwhich can be installed using pip:\n    $ pip install -U kaleido\n",
     "output_type": "error",
     "traceback": [
      "\u001b[1;31m---------------------------------------------------------------------------\u001b[0m",
      "\u001b[1;31mValueError\u001b[0m                                Traceback (most recent call last)",
      "Cell \u001b[1;32mIn[134], line 13\u001b[0m\n\u001b[0;32m      2\u001b[0m fig_scatter \u001b[38;5;241m=\u001b[39m px\u001b[38;5;241m.\u001b[39mscatter(data, x \u001b[38;5;241m=\u001b[39m \u001b[38;5;124m'\u001b[39m\u001b[38;5;124mAdvertisingSpend\u001b[39m\u001b[38;5;124m'\u001b[39m, y \u001b[38;5;241m=\u001b[39m \u001b[38;5;124m'\u001b[39m\u001b[38;5;124mSales\u001b[39m\u001b[38;5;124m'\u001b[39m,\n\u001b[0;32m      3\u001b[0m                          title \u001b[38;5;241m=\u001b[39m \u001b[38;5;124m'\u001b[39m\u001b[38;5;124mSales vs AdvertisingSpend\u001b[39m\u001b[38;5;124m'\u001b[39m,\n\u001b[0;32m      4\u001b[0m                          labels \u001b[38;5;241m=\u001b[39m {\u001b[38;5;124m'\u001b[39m\u001b[38;5;124mAdvertisingSpend\u001b[39m\u001b[38;5;124m'\u001b[39m:\u001b[38;5;124m'\u001b[39m\u001b[38;5;124mAdvertising Spend (in thousands)\u001b[39m\u001b[38;5;124m'\u001b[39m,\n\u001b[0;32m      5\u001b[0m                                  \u001b[38;5;124m'\u001b[39m\u001b[38;5;124mSales\u001b[39m\u001b[38;5;124m'\u001b[39m:\u001b[38;5;124m'\u001b[39m\u001b[38;5;124mSales (in thousand units)\u001b[39m\u001b[38;5;124m'\u001b[39m},\n\u001b[0;32m      6\u001b[0m                          template \u001b[38;5;241m=\u001b[39m \u001b[38;5;124m'\u001b[39m\u001b[38;5;124mplotly_white\u001b[39m\u001b[38;5;124m'\u001b[39m)\n\u001b[0;32m      7\u001b[0m fig_scatter\u001b[38;5;241m.\u001b[39mupdate_layout(\n\u001b[0;32m      8\u001b[0m     title_x \u001b[38;5;241m=\u001b[39m \u001b[38;5;241m0.5\u001b[39m,\n\u001b[0;32m      9\u001b[0m     margin \u001b[38;5;241m=\u001b[39m \u001b[38;5;28mdict\u001b[39m(l\u001b[38;5;241m=\u001b[39m\u001b[38;5;241m40\u001b[39m, r\u001b[38;5;241m=\u001b[39m\u001b[38;5;241m40\u001b[39m, t\u001b[38;5;241m=\u001b[39m\u001b[38;5;241m50\u001b[39m, b\u001b[38;5;241m=\u001b[39m\u001b[38;5;241m40\u001b[39m),\n\u001b[0;32m     10\u001b[0m     width\u001b[38;5;241m=\u001b[39m\u001b[38;5;241m600\u001b[39m,\n\u001b[0;32m     11\u001b[0m     height\u001b[38;5;241m=\u001b[39m\u001b[38;5;241m400\u001b[39m\n\u001b[0;32m     12\u001b[0m )\n\u001b[1;32m---> 13\u001b[0m fig_scatter\u001b[38;5;241m.\u001b[39mshow()\n",
      "File \u001b[1;32m~\\anaconda3\\Lib\\site-packages\\plotly\\basedatatypes.py:3410\u001b[0m, in \u001b[0;36mBaseFigure.show\u001b[1;34m(self, *args, **kwargs)\u001b[0m\n\u001b[0;32m   3377\u001b[0m \u001b[38;5;250m\u001b[39m\u001b[38;5;124;03m\"\"\"\u001b[39;00m\n\u001b[0;32m   3378\u001b[0m \u001b[38;5;124;03mShow a figure using either the default renderer(s) or the renderer(s)\u001b[39;00m\n\u001b[0;32m   3379\u001b[0m \u001b[38;5;124;03mspecified by the renderer argument\u001b[39;00m\n\u001b[1;32m   (...)\u001b[0m\n\u001b[0;32m   3406\u001b[0m \u001b[38;5;124;03mNone\u001b[39;00m\n\u001b[0;32m   3407\u001b[0m \u001b[38;5;124;03m\"\"\"\u001b[39;00m\n\u001b[0;32m   3408\u001b[0m \u001b[38;5;28;01mimport\u001b[39;00m \u001b[38;5;21;01mplotly\u001b[39;00m\u001b[38;5;21;01m.\u001b[39;00m\u001b[38;5;21;01mio\u001b[39;00m \u001b[38;5;28;01mas\u001b[39;00m \u001b[38;5;21;01mpio\u001b[39;00m\n\u001b[1;32m-> 3410\u001b[0m \u001b[38;5;28;01mreturn\u001b[39;00m pio\u001b[38;5;241m.\u001b[39mshow(\u001b[38;5;28mself\u001b[39m, \u001b[38;5;241m*\u001b[39margs, \u001b[38;5;241m*\u001b[39m\u001b[38;5;241m*\u001b[39mkwargs)\n",
      "File \u001b[1;32m~\\anaconda3\\Lib\\site-packages\\plotly\\io\\_renderers.py:386\u001b[0m, in \u001b[0;36mshow\u001b[1;34m(fig, renderer, validate, **kwargs)\u001b[0m\n\u001b[0;32m    383\u001b[0m fig_dict \u001b[38;5;241m=\u001b[39m validate_coerce_fig_to_dict(fig, validate)\n\u001b[0;32m    385\u001b[0m \u001b[38;5;66;03m# Mimetype renderers\u001b[39;00m\n\u001b[1;32m--> 386\u001b[0m bundle \u001b[38;5;241m=\u001b[39m renderers\u001b[38;5;241m.\u001b[39m_build_mime_bundle(fig_dict, renderers_string\u001b[38;5;241m=\u001b[39mrenderer, \u001b[38;5;241m*\u001b[39m\u001b[38;5;241m*\u001b[39mkwargs)\n\u001b[0;32m    387\u001b[0m \u001b[38;5;28;01mif\u001b[39;00m bundle:\n\u001b[0;32m    388\u001b[0m     \u001b[38;5;28;01mif\u001b[39;00m \u001b[38;5;129;01mnot\u001b[39;00m ipython_display:\n",
      "File \u001b[1;32m~\\anaconda3\\Lib\\site-packages\\plotly\\io\\_renderers.py:294\u001b[0m, in \u001b[0;36mRenderersConfig._build_mime_bundle\u001b[1;34m(self, fig_dict, renderers_string, **kwargs)\u001b[0m\n\u001b[0;32m    291\u001b[0m             \u001b[38;5;28;01mif\u001b[39;00m \u001b[38;5;28mhasattr\u001b[39m(renderer, k):\n\u001b[0;32m    292\u001b[0m                 \u001b[38;5;28msetattr\u001b[39m(renderer, k, v)\n\u001b[1;32m--> 294\u001b[0m         bundle\u001b[38;5;241m.\u001b[39mupdate(renderer\u001b[38;5;241m.\u001b[39mto_mimebundle(fig_dict))\n\u001b[0;32m    296\u001b[0m \u001b[38;5;28;01mreturn\u001b[39;00m bundle\n",
      "File \u001b[1;32m~\\anaconda3\\Lib\\site-packages\\plotly\\io\\_base_renderers.py:126\u001b[0m, in \u001b[0;36mImageRenderer.to_mimebundle\u001b[1;34m(self, fig_dict)\u001b[0m\n\u001b[0;32m    125\u001b[0m \u001b[38;5;28;01mdef\u001b[39;00m \u001b[38;5;21mto_mimebundle\u001b[39m(\u001b[38;5;28mself\u001b[39m, fig_dict):\n\u001b[1;32m--> 126\u001b[0m     image_bytes \u001b[38;5;241m=\u001b[39m to_image(\n\u001b[0;32m    127\u001b[0m         fig_dict,\n\u001b[0;32m    128\u001b[0m         \u001b[38;5;28mformat\u001b[39m\u001b[38;5;241m=\u001b[39m\u001b[38;5;28mself\u001b[39m\u001b[38;5;241m.\u001b[39mformat,\n\u001b[0;32m    129\u001b[0m         width\u001b[38;5;241m=\u001b[39m\u001b[38;5;28mself\u001b[39m\u001b[38;5;241m.\u001b[39mwidth,\n\u001b[0;32m    130\u001b[0m         height\u001b[38;5;241m=\u001b[39m\u001b[38;5;28mself\u001b[39m\u001b[38;5;241m.\u001b[39mheight,\n\u001b[0;32m    131\u001b[0m         scale\u001b[38;5;241m=\u001b[39m\u001b[38;5;28mself\u001b[39m\u001b[38;5;241m.\u001b[39mscale,\n\u001b[0;32m    132\u001b[0m         validate\u001b[38;5;241m=\u001b[39m\u001b[38;5;28;01mFalse\u001b[39;00m,\n\u001b[0;32m    133\u001b[0m         engine\u001b[38;5;241m=\u001b[39m\u001b[38;5;28mself\u001b[39m\u001b[38;5;241m.\u001b[39mengine,\n\u001b[0;32m    134\u001b[0m     )\n\u001b[0;32m    136\u001b[0m     \u001b[38;5;28;01mif\u001b[39;00m \u001b[38;5;28mself\u001b[39m\u001b[38;5;241m.\u001b[39mb64_encode:\n\u001b[0;32m    137\u001b[0m         image_str \u001b[38;5;241m=\u001b[39m base64\u001b[38;5;241m.\u001b[39mb64encode(image_bytes)\u001b[38;5;241m.\u001b[39mdecode(\u001b[38;5;124m\"\u001b[39m\u001b[38;5;124mutf8\u001b[39m\u001b[38;5;124m\"\u001b[39m)\n",
      "File \u001b[1;32m~\\anaconda3\\Lib\\site-packages\\plotly\\io\\_kaleido.py:132\u001b[0m, in \u001b[0;36mto_image\u001b[1;34m(fig, format, width, height, scale, validate, engine)\u001b[0m\n\u001b[0;32m    130\u001b[0m     \u001b[38;5;66;03m# Raise informative error message if Kaleido is not installed\u001b[39;00m\n\u001b[0;32m    131\u001b[0m     \u001b[38;5;28;01mif\u001b[39;00m scope \u001b[38;5;129;01mis\u001b[39;00m \u001b[38;5;28;01mNone\u001b[39;00m:\n\u001b[1;32m--> 132\u001b[0m         \u001b[38;5;28;01mraise\u001b[39;00m \u001b[38;5;167;01mValueError\u001b[39;00m(\n\u001b[0;32m    133\u001b[0m \u001b[38;5;250m            \u001b[39m\u001b[38;5;124;03m\"\"\"\u001b[39;00m\n\u001b[0;32m    134\u001b[0m \u001b[38;5;124;03mImage export using the \"kaleido\" engine requires the kaleido package,\u001b[39;00m\n\u001b[0;32m    135\u001b[0m \u001b[38;5;124;03mwhich can be installed using pip:\u001b[39;00m\n\u001b[0;32m    136\u001b[0m \u001b[38;5;124;03m    $ pip install -U kaleido\u001b[39;00m\n\u001b[0;32m    137\u001b[0m \u001b[38;5;124;03m\"\"\"\u001b[39;00m\n\u001b[0;32m    138\u001b[0m         )\n\u001b[0;32m    140\u001b[0m     \u001b[38;5;66;03m# Validate figure\u001b[39;00m\n\u001b[0;32m    141\u001b[0m     \u001b[38;5;66;03m# ---------------\u001b[39;00m\n\u001b[0;32m    142\u001b[0m     fig_dict \u001b[38;5;241m=\u001b[39m validate_coerce_fig_to_dict(fig, validate)\n",
      "\u001b[1;31mValueError\u001b[0m: \nImage export using the \"kaleido\" engine requires the kaleido package,\nwhich can be installed using pip:\n    $ pip install -U kaleido\n"
     ]
    }
   ],
   "source": [
    "#creating a scatter plot to visualise relationship\n",
    "fig_scatter = px.scatter(data, x = 'AdvertisingSpend', y = 'Sales',\n",
    "                         title = 'Sales vs AdvertisingSpend',\n",
    "                         labels = {'AdvertisingSpend':'Advertising Spend (in thousands)',\n",
    "                                 'Sales':'Sales (in thousand units)'},\n",
    "                         template = 'plotly_white')\n",
    "fig_scatter.update_layout(\n",
    "    title_x = 0.5,\n",
    "    margin = dict(l=40, r=40, t=50, b=40),\n",
    "    width=600,\n",
    "    height=400\n",
    ")\n",
    "fig_scatter.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "6ee05419-0f72-4d82-b29b-93010d725110",
   "metadata": {},
   "source": [
    "Plot above shows a linear relationship between advertising spend and sales, as advertising spend increases, sales tend to increase as well. This confirms that we can use a linear regression model.\n",
    "\n",
    "Ordinary Least Squares (OLS) requires to add a constant term (the intercept) to out predictor variable."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 137,
   "id": "6a4f7cd7-53b8-4d80-bae8-872248166a03",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "                            OLS Regression Results                            \n",
      "==============================================================================\n",
      "Dep. Variable:                  Sales   R-squared:                       0.768\n",
      "Model:                            OLS   Adj. R-squared:                  0.763\n",
      "Method:                 Least Squares   F-statistic:                     159.2\n",
      "Date:                Thu, 17 Dec 2026   Prob (F-statistic):           7.46e-17\n",
      "Time:                        15:14:06   Log-Likelihood:                -146.55\n",
      "No. Observations:                  50   AIC:                             297.1\n",
      "Df Residuals:                      48   BIC:                             300.9\n",
      "Df Model:                           1                                         \n",
      "Covariance Type:            nonrobust                                         \n",
      "====================================================================================\n",
      "                       coef    std err          t      P>|t|      [0.025      0.975]\n",
      "------------------------------------------------------------------------------------\n",
      "const               50.4834      1.213     41.624      0.000      48.045      52.922\n",
      "AdvertisingSpend     2.8883      0.229     12.616      0.000       2.428       3.349\n",
      "==============================================================================\n",
      "Omnibus:                        2.171   Durbin-Watson:                   2.127\n",
      "Prob(Omnibus):                  0.338   Jarque-Bera (JB):                1.664\n",
      "Skew:                          -0.447   Prob(JB):                        0.435\n",
      "Kurtosis:                       3.036   Cond. No.                         10.1\n",
      "==============================================================================\n",
      "\n",
      "Notes:\n",
      "[1] Standard Errors assume that the covariance matrix of the errors is correctly specified.\n"
     ]
    }
   ],
   "source": [
    "#prepearing data for OlS\n",
    "X = data['AdvertisingSpend']\n",
    "y = data['Sales']\n",
    "\n",
    "#adding intercept term to predictor\n",
    "X = sm.add_constant(X)\n",
    "\n",
    "#fit the model\n",
    "model_sm = sm.OLS(y, X)\n",
    "results_sm = model_sm.fit()\n",
    "\n",
    "#model summary\n",
    "print(results_sm.summary())"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "88db0dad-ec03-4f42-bcec-684ab08c5080",
   "metadata": {},
   "source": [
    "Interpreting Summary : \n",
    "1. Dep. Varibale : Confirms Sales as the dependent variable.\n",
    "2. Model : Ordinary Least Square.\n",
    "3. R-Square : 76.8% of the variance in Sales is explained by AdvertisingSpend using this linear model.\n",
    "4. Adj. R-Square : 76.3% is the R-Square value but adjusted for number of predictors.\n",
    "5. F-statistic : 159.2, significane level of the model.\n",
    "6. Prob (F-statistic) : 7.46e-17, p-value associated with the F-statistic. A very small value which indicates that the model is statistically significant.\n",
    "7. coef :\n",
    "   1. const : 50.4834, this is the estimated intercept. It suggests that if advertising spend was 0, then sales would be approx 50.48 thousand units.\n",
    "   2. AdvertisingSpend : 2.8883, this is the estimated slope. It suggests that for each additional thousand dollars spend on advertising, sales are to increase by approx 2.88 thousand units.\n",
    "8. std err : Errors of the coefficient estimates.\n",
    "9. t : t-statistic value, testing the Null Hypothesis that the coefficient is zero.\n",
    "10. P>|t| : p-value associated with t-statistic. A small value (0.000) suggests that both estimates are statistically significant predictors in the model.\n",
    "11. [0.025, 0.975] : 95% confidence interval, we are 95% confident that our true intercept lies between 2.428, 3.349."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 140,
   "id": "533ada5e-8a38-46c4-b0c8-a443239e8d7f",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Intercept beta_0 is 50.4834\n",
      "Coefficient beta_1 is 2.8883\n"
     ]
    }
   ],
   "source": [
    "#prepare data for Sickit-learn\n",
    "X_sk = data[['AdvertisingSpend']]\n",
    "y_sk = data['Sales']\n",
    "\n",
    "#initialise and fit\n",
    "model_sk = LinearRegression()\n",
    "model_sk.fit(X_sk, y_sk)\n",
    "\n",
    "#getting coefficients\n",
    "intercept = model_sk.intercept_\n",
    "coefficient = model_sk.coef_[0]\n",
    "\n",
    "print(f'Intercept beta_0 is {intercept:.4f}')\n",
    "print(f'Coefficient beta_1 is {coefficient:.4f}')"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 142,
   "id": "3316b47d-6818-4898-ac91-93c506d7d8ae",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Mean Squared Error is 20.5768\n",
      "R-Squared Score is 0.7683\n"
     ]
    }
   ],
   "source": [
    "#make preds on train data\n",
    "y_pred_sk = model_sk.predict(X_sk)\n",
    "\n",
    "#calculate evals\n",
    "mse = mean_squared_error(y_sk, y_pred_sk)\n",
    "r2 = r2_score(y_sk, y_pred_sk)\n",
    "\n",
    "print(f'Mean Squared Error is {mse:.4f}')\n",
    "print(f'R-Squared Score is {r2:.4f}')"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 144,
   "id": "efbe91b3-df6f-4865-b816-0d88cd64a6e5",
   "metadata": {},
   "outputs": [
    {
     "ename": "ValueError",
     "evalue": "\nImage export using the \"kaleido\" engine requires the kaleido package,\nwhich can be installed using pip:\n    $ pip install -U kaleido\n",
     "output_type": "error",
     "traceback": [
      "\u001b[1;31m---------------------------------------------------------------------------\u001b[0m",
      "\u001b[1;31mValueError\u001b[0m                                Traceback (most recent call last)",
      "Cell \u001b[1;32mIn[144], line 23\u001b[0m\n\u001b[0;32m     12\u001b[0m fig_line\u001b[38;5;241m.\u001b[39madd_trace(go\u001b[38;5;241m.\u001b[39mScatter(x\u001b[38;5;241m=\u001b[39mdata[\u001b[38;5;124m'\u001b[39m\u001b[38;5;124mAdvertisingSpend\u001b[39m\u001b[38;5;124m'\u001b[39m], y\u001b[38;5;241m=\u001b[39my_pred_sk,\n\u001b[0;32m     13\u001b[0m                               mode\u001b[38;5;241m=\u001b[39m\u001b[38;5;124m'\u001b[39m\u001b[38;5;124mlines\u001b[39m\u001b[38;5;124m'\u001b[39m,\n\u001b[0;32m     14\u001b[0m                               name\u001b[38;5;241m=\u001b[39m\u001b[38;5;124m'\u001b[39m\u001b[38;5;124mFitted Line\u001b[39m\u001b[38;5;124m'\u001b[39m,\n\u001b[0;32m     15\u001b[0m                               line\u001b[38;5;241m=\u001b[39m\u001b[38;5;28mdict\u001b[39m(color\u001b[38;5;241m=\u001b[39m\u001b[38;5;124m'\u001b[39m\u001b[38;5;124m#fa5252\u001b[39m\u001b[38;5;124m'\u001b[39m, width\u001b[38;5;241m=\u001b[39m\u001b[38;5;241m2\u001b[39m)))\n\u001b[0;32m     16\u001b[0m fig_line\u001b[38;5;241m.\u001b[39mupdate_layout(\n\u001b[0;32m     17\u001b[0m     title\u001b[38;5;241m=\u001b[39m\u001b[38;5;241m0.5\u001b[39m,\n\u001b[0;32m     18\u001b[0m     margin\u001b[38;5;241m=\u001b[39m\u001b[38;5;28mdict\u001b[39m(l\u001b[38;5;241m=\u001b[39m\u001b[38;5;241m40\u001b[39m, r\u001b[38;5;241m=\u001b[39m\u001b[38;5;241m40\u001b[39m, t\u001b[38;5;241m=\u001b[39m\u001b[38;5;241m50\u001b[39m, b\u001b[38;5;241m=\u001b[39m\u001b[38;5;241m40\u001b[39m),\n\u001b[1;32m   (...)\u001b[0m\n\u001b[0;32m     21\u001b[0m     showlegend\u001b[38;5;241m=\u001b[39m\u001b[38;5;28;01mTrue\u001b[39;00m\n\u001b[0;32m     22\u001b[0m )\n\u001b[1;32m---> 23\u001b[0m fig_line\u001b[38;5;241m.\u001b[39mshow()\n",
      "File \u001b[1;32m~\\anaconda3\\Lib\\site-packages\\plotly\\basedatatypes.py:3410\u001b[0m, in \u001b[0;36mBaseFigure.show\u001b[1;34m(self, *args, **kwargs)\u001b[0m\n\u001b[0;32m   3377\u001b[0m \u001b[38;5;250m\u001b[39m\u001b[38;5;124;03m\"\"\"\u001b[39;00m\n\u001b[0;32m   3378\u001b[0m \u001b[38;5;124;03mShow a figure using either the default renderer(s) or the renderer(s)\u001b[39;00m\n\u001b[0;32m   3379\u001b[0m \u001b[38;5;124;03mspecified by the renderer argument\u001b[39;00m\n\u001b[1;32m   (...)\u001b[0m\n\u001b[0;32m   3406\u001b[0m \u001b[38;5;124;03mNone\u001b[39;00m\n\u001b[0;32m   3407\u001b[0m \u001b[38;5;124;03m\"\"\"\u001b[39;00m\n\u001b[0;32m   3408\u001b[0m \u001b[38;5;28;01mimport\u001b[39;00m \u001b[38;5;21;01mplotly\u001b[39;00m\u001b[38;5;21;01m.\u001b[39;00m\u001b[38;5;21;01mio\u001b[39;00m \u001b[38;5;28;01mas\u001b[39;00m \u001b[38;5;21;01mpio\u001b[39;00m\n\u001b[1;32m-> 3410\u001b[0m \u001b[38;5;28;01mreturn\u001b[39;00m pio\u001b[38;5;241m.\u001b[39mshow(\u001b[38;5;28mself\u001b[39m, \u001b[38;5;241m*\u001b[39margs, \u001b[38;5;241m*\u001b[39m\u001b[38;5;241m*\u001b[39mkwargs)\n",
      "File \u001b[1;32m~\\anaconda3\\Lib\\site-packages\\plotly\\io\\_renderers.py:386\u001b[0m, in \u001b[0;36mshow\u001b[1;34m(fig, renderer, validate, **kwargs)\u001b[0m\n\u001b[0;32m    383\u001b[0m fig_dict \u001b[38;5;241m=\u001b[39m validate_coerce_fig_to_dict(fig, validate)\n\u001b[0;32m    385\u001b[0m \u001b[38;5;66;03m# Mimetype renderers\u001b[39;00m\n\u001b[1;32m--> 386\u001b[0m bundle \u001b[38;5;241m=\u001b[39m renderers\u001b[38;5;241m.\u001b[39m_build_mime_bundle(fig_dict, renderers_string\u001b[38;5;241m=\u001b[39mrenderer, \u001b[38;5;241m*\u001b[39m\u001b[38;5;241m*\u001b[39mkwargs)\n\u001b[0;32m    387\u001b[0m \u001b[38;5;28;01mif\u001b[39;00m bundle:\n\u001b[0;32m    388\u001b[0m     \u001b[38;5;28;01mif\u001b[39;00m \u001b[38;5;129;01mnot\u001b[39;00m ipython_display:\n",
      "File \u001b[1;32m~\\anaconda3\\Lib\\site-packages\\plotly\\io\\_renderers.py:294\u001b[0m, in \u001b[0;36mRenderersConfig._build_mime_bundle\u001b[1;34m(self, fig_dict, renderers_string, **kwargs)\u001b[0m\n\u001b[0;32m    291\u001b[0m             \u001b[38;5;28;01mif\u001b[39;00m \u001b[38;5;28mhasattr\u001b[39m(renderer, k):\n\u001b[0;32m    292\u001b[0m                 \u001b[38;5;28msetattr\u001b[39m(renderer, k, v)\n\u001b[1;32m--> 294\u001b[0m         bundle\u001b[38;5;241m.\u001b[39mupdate(renderer\u001b[38;5;241m.\u001b[39mto_mimebundle(fig_dict))\n\u001b[0;32m    296\u001b[0m \u001b[38;5;28;01mreturn\u001b[39;00m bundle\n",
      "File \u001b[1;32m~\\anaconda3\\Lib\\site-packages\\plotly\\io\\_base_renderers.py:126\u001b[0m, in \u001b[0;36mImageRenderer.to_mimebundle\u001b[1;34m(self, fig_dict)\u001b[0m\n\u001b[0;32m    125\u001b[0m \u001b[38;5;28;01mdef\u001b[39;00m \u001b[38;5;21mto_mimebundle\u001b[39m(\u001b[38;5;28mself\u001b[39m, fig_dict):\n\u001b[1;32m--> 126\u001b[0m     image_bytes \u001b[38;5;241m=\u001b[39m to_image(\n\u001b[0;32m    127\u001b[0m         fig_dict,\n\u001b[0;32m    128\u001b[0m         \u001b[38;5;28mformat\u001b[39m\u001b[38;5;241m=\u001b[39m\u001b[38;5;28mself\u001b[39m\u001b[38;5;241m.\u001b[39mformat,\n\u001b[0;32m    129\u001b[0m         width\u001b[38;5;241m=\u001b[39m\u001b[38;5;28mself\u001b[39m\u001b[38;5;241m.\u001b[39mwidth,\n\u001b[0;32m    130\u001b[0m         height\u001b[38;5;241m=\u001b[39m\u001b[38;5;28mself\u001b[39m\u001b[38;5;241m.\u001b[39mheight,\n\u001b[0;32m    131\u001b[0m         scale\u001b[38;5;241m=\u001b[39m\u001b[38;5;28mself\u001b[39m\u001b[38;5;241m.\u001b[39mscale,\n\u001b[0;32m    132\u001b[0m         validate\u001b[38;5;241m=\u001b[39m\u001b[38;5;28;01mFalse\u001b[39;00m,\n\u001b[0;32m    133\u001b[0m         engine\u001b[38;5;241m=\u001b[39m\u001b[38;5;28mself\u001b[39m\u001b[38;5;241m.\u001b[39mengine,\n\u001b[0;32m    134\u001b[0m     )\n\u001b[0;32m    136\u001b[0m     \u001b[38;5;28;01mif\u001b[39;00m \u001b[38;5;28mself\u001b[39m\u001b[38;5;241m.\u001b[39mb64_encode:\n\u001b[0;32m    137\u001b[0m         image_str \u001b[38;5;241m=\u001b[39m base64\u001b[38;5;241m.\u001b[39mb64encode(image_bytes)\u001b[38;5;241m.\u001b[39mdecode(\u001b[38;5;124m\"\u001b[39m\u001b[38;5;124mutf8\u001b[39m\u001b[38;5;124m\"\u001b[39m)\n",
      "File \u001b[1;32m~\\anaconda3\\Lib\\site-packages\\plotly\\io\\_kaleido.py:132\u001b[0m, in \u001b[0;36mto_image\u001b[1;34m(fig, format, width, height, scale, validate, engine)\u001b[0m\n\u001b[0;32m    130\u001b[0m     \u001b[38;5;66;03m# Raise informative error message if Kaleido is not installed\u001b[39;00m\n\u001b[0;32m    131\u001b[0m     \u001b[38;5;28;01mif\u001b[39;00m scope \u001b[38;5;129;01mis\u001b[39;00m \u001b[38;5;28;01mNone\u001b[39;00m:\n\u001b[1;32m--> 132\u001b[0m         \u001b[38;5;28;01mraise\u001b[39;00m \u001b[38;5;167;01mValueError\u001b[39;00m(\n\u001b[0;32m    133\u001b[0m \u001b[38;5;250m            \u001b[39m\u001b[38;5;124;03m\"\"\"\u001b[39;00m\n\u001b[0;32m    134\u001b[0m \u001b[38;5;124;03mImage export using the \"kaleido\" engine requires the kaleido package,\u001b[39;00m\n\u001b[0;32m    135\u001b[0m \u001b[38;5;124;03mwhich can be installed using pip:\u001b[39;00m\n\u001b[0;32m    136\u001b[0m \u001b[38;5;124;03m    $ pip install -U kaleido\u001b[39;00m\n\u001b[0;32m    137\u001b[0m \u001b[38;5;124;03m\"\"\"\u001b[39;00m\n\u001b[0;32m    138\u001b[0m         )\n\u001b[0;32m    140\u001b[0m     \u001b[38;5;66;03m# Validate figure\u001b[39;00m\n\u001b[0;32m    141\u001b[0m     \u001b[38;5;66;03m# ---------------\u001b[39;00m\n\u001b[0;32m    142\u001b[0m     fig_dict \u001b[38;5;241m=\u001b[39m validate_coerce_fig_to_dict(fig, validate)\n",
      "\u001b[1;31mValueError\u001b[0m: \nImage export using the \"kaleido\" engine requires the kaleido package,\nwhich can be installed using pip:\n    $ pip install -U kaleido\n"
     ]
    }
   ],
   "source": [
    "#visualize the line fit\n",
    "\n",
    "#create scatter plot\n",
    "fig_line = px.scatter(data, x = 'AdvertisingSpend', y = 'Sales',\n",
    "                         title = 'Sales vs AdvertisingSpend',\n",
    "                         labels = {'AdvertisingSpend':'Advertising Spend (in thousands)',\n",
    "                                 'Sales':'Sales (in thousand units)'},\n",
    "                         template = 'plotly_white')\n",
    "\n",
    "#add regression line\n",
    "#line equation : y = intercept + coefficient * x\n",
    "fig_line.add_trace(go.Scatter(x=data['AdvertisingSpend'], y=y_pred_sk,\n",
    "                              mode='lines',\n",
    "                              name='Fitted Line',\n",
    "                              line=dict(color='#fa5252', width=2)))\n",
    "fig_line.update_layout(\n",
    "    title=0.5,\n",
    "    margin=dict(l=40, r=40, t=50, b=40),\n",
    "    width=600,\n",
    "    height=400,\n",
    "    showlegend=True\n",
    ")\n",
    "fig_line.show()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "79a93baf-d4ff-4cae-ba2a-ffd1f2fcae81",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "14a0917f-6c67-49c3-b4b1-389ec9671265",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "a8cbd6d2-e63b-47f4-90ab-8dadaed00872",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "f0a73804-3822-4df8-8519-bb69eade82ad",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.12.7"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
