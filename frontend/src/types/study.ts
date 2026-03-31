export interface Study {
  id: number;
  title: string;
  description: string;
  category: string;
  location: string;
  meeting_time: string;
  max_members: number;
  is_open: boolean;
  created_at: string;
}

export interface StudyListItem {
  id: number;
  title: string;
  category: string;
  location: string;
  meeting_time: string;
  is_open: boolean;
  created_at: string;
}

export interface StudySearchItem {
  id: number;
  title: string;
  category: string;
  location: string;
  meeting_time: string;
  description: string;
  score: number;
}

export interface StudySearchResponse {
  answer: string;
  items: StudySearchItem[];
}

export interface StudyCreateRequest {
  title: string;
  description: string;
  category: string;
  location: string;
  meeting_time: string;
  max_members: number;
  is_open: boolean;
}

export interface StudySearchRequest {
  query: string;
  top_k?: number;
  category?: string;
  location?: string;
  only_open?: boolean;
}

export interface StudyCommandResponse {
  success: boolean;
  study_id: number;
  message: string;
}
