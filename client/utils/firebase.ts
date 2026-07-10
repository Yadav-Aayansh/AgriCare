import { Platform } from 'react-native';
import { initializeApp, getApps, getApp } from 'firebase/app';
import { getAuth } from 'firebase/auth';
import { getFirestore } from 'firebase/firestore';
import ReactNativeFirebase from '@react-native-firebase/app';
import ReactNativeFirebaseAuth from '@react-native-firebase/auth';
import ReactNativeFirebaseFirestore from '@react-native-firebase/firestore';

let app;
let auth;
let db;

if (Platform.OS !== 'web') {
  // React Native Firebase for mobile
  if (ReactNativeFirebase.apps.length === 0) {
    // Initialize with default options, assuming you have a firebase.json or google-services.json
    app = ReactNativeFirebase.initializeApp({}); 
  } else {
    app = ReactNativeFirebase.app();
  }
  auth = ReactNativeFirebaseAuth();
  db = ReactNativeFirebaseFirestore();
  console.log('React Native Firebase initialized');
} else {
  // Firebase JS SDK for web
  const firebaseConfig = {
      apiKey: process.env.EXPO_PUBLIC_FIREBASE_API_KEY,
      authDomain: process.env.EXPO_PUBLIC_FIREBASE_AUTH_DOMAIN,
      projectId: process.env.EXPO_PUBLIC_FIREBASE_PROJECT_ID,
      storageBucket: process.env.EXPO_PUBLIC_FIREBASE_STORAGE_BUCKET,
      messagingSenderId: process.env.EXPO_PUBLIC_FIREBASE_MESSAGING_SENDER_ID,
      appId: process.env.EXPO_PUBLIC_FIREBASE_APP_ID,
      measurementId: process.env.EXPO_PUBLIC_FIREBASE_MEASUREMENT_ID,
  };

  if (getApps().length === 0) {
    app = initializeApp(firebaseConfig);
  } else {
    app = getApp();
  }
  auth = getAuth(app);
  db = getFirestore(app);
  console.log('Firebase JS SDK initialized for web');
}

export { app, auth, db };
export default app;
